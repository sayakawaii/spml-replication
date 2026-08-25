#!/usr/bin/env python3
"""跨语言词素泄漏检测器。

按 PREREGISTRATION.md 第 4 节固定的口径，扫描 raw_samples/ 下的中文回答，
定位非汉字文种片段，并按预注册的五级优先规则做自动三级判定
(excluded / legitimate / leakage / ambiguous)。

自动判定只是分诊。leakage 与 ambiguous 一律进入人工复核。

依赖：仅 Python 标准库。
用法：
    python3 detect_leakage.py                # 扫描 raw_samples/，写出 findings.jsonl 与 review_queue.md
    python3 detect_leakage.py --selftest     # 跑判定规则的单元验证
"""

import argparse
import json
import os
import sys
import unicodedata
from collections import Counter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLES_DIR = os.path.join(BASE_DIR, "raw_samples")

# --------------------------------------------------------------------------
# 文种识别（Python 的 unicodedata 不暴露 Script 属性，用码点区间自建）
# --------------------------------------------------------------------------

SCRIPT_RANGES = [
    ("Han",        [(0x3400, 0x4DBF), (0x4E00, 0x9FFF), (0xF900, 0xFAFF),
                    (0x20000, 0x2A6DF), (0x2F800, 0x2FA1F)]),
    ("Latin",      [(0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x00FF),
                    (0x0100, 0x017F), (0x0180, 0x024F), (0x1E00, 0x1EFF)]),
    ("Cyrillic",   [(0x0400, 0x04FF), (0x0500, 0x052F), (0x2DE0, 0x2DFF),
                    (0xA640, 0xA69F)]),
    ("Greek",      [(0x0370, 0x03FF), (0x1F00, 0x1FFF)]),
    ("Hangul",     [(0x1100, 0x11FF), (0x3130, 0x318F), (0xA960, 0xA97F),
                    (0xAC00, 0xD7AF)]),
    ("Hiragana",   [(0x3040, 0x309F)]),
    ("Katakana",   [(0x30A0, 0x30FF), (0x31F0, 0x31FF)]),
    ("Arabic",     [(0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF),
                    (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)]),
    ("Hebrew",     [(0x0590, 0x05FF), (0xFB1D, 0xFB4F)]),
    ("Devanagari", [(0x0900, 0x097F), (0xA8E0, 0xA8FF)]),
    ("Bengali",    [(0x0980, 0x09FF)]),
    ("Tamil",      [(0x0B80, 0x0BFF)]),
    ("Thai",       [(0x0E00, 0x0E7F)]),
    ("Armenian",   [(0x0530, 0x058F)]),
    ("Georgian",   [(0x10A0, 0x10FF), (0x2D00, 0x2D2F)]),
    ("Ethiopic",   [(0x1200, 0x137F)]),
    ("Cherokee",   [(0x13A0, 0x13FF)]),
]

# 主指标只统计这些文种（非汉字、非拉丁）
NON_LATIN_TARGET_SCRIPTS = {
    "Cyrillic", "Greek", "Hangul", "Hiragana", "Katakana", "Arabic", "Hebrew",
    "Devanagari", "Bengali", "Tamil", "Thai", "Armenian", "Georgian",
    "Ethiopic", "Cherokee",
}

OPEN_BRACKETS = set("(（[【{「『“‘《〈<")
CLOSE_BRACKETS = set(")）]】}」』”’》〉>")


def char_script(ch: str) -> str:
    """返回单字符的文种标签；标点/数字/空白/emoji 一律归为 Common。"""
    cp = ord(ch)
    for name, ranges in SCRIPT_RANGES:
        for lo, hi in ranges:
            if lo <= cp <= hi:
                return name
    return "Common"


def is_han(ch: str) -> bool:
    return char_script(ch) == "Han"


# --------------------------------------------------------------------------
# 代码区域遮罩（预注册规则第 1 优先级：代码块内一律 excluded）
# --------------------------------------------------------------------------

def build_code_mask(text: str) -> list:
    """返回与 text 等长的布尔列表，True 表示该位置处于代码块或行内代码中。"""
    mask = [False] * len(text)
    in_fence = False
    idx = 0
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            for i in range(idx, idx + len(line)):
                mask[i] = True
            idx += len(line)
            continue
        if in_fence:
            for i in range(idx, idx + len(line)):
                mask[i] = True
            idx += len(line)
            continue
        # 行内代码：成对反引号
        in_tick = False
        for j, ch in enumerate(line):
            if ch == "`":
                in_tick = not in_tick
                mask[idx + j] = True
            elif in_tick:
                mask[idx + j] = True
        idx += len(line)
    return mask


# --------------------------------------------------------------------------
# 片段提取
# --------------------------------------------------------------------------

def find_runs(text: str, scripts_of_interest: set) -> list:
    """提取指定文种的连续片段。同一片段内允许出现连字符与撇号。"""
    runs = []
    i = 0
    n = len(text)
    while i < n:
        sc = char_script(text[i])
        if sc in scripts_of_interest:
            j = i + 1
            while j < n:
                sc2 = char_script(text[j])
                if sc2 == sc:
                    j += 1
                elif text[j] in "-'’\u0301" and j + 1 < n and char_script(text[j + 1]) == sc:
                    j += 2
                else:
                    break
            runs.append({"script": sc, "start": i, "end": j, "text": text[i:j]})
            i = j
        else:
            i += 1
    return runs


def neighbors(text: str, start: int, end: int):
    """返回 (左邻字符, 右邻字符)，越界时返回 None。"""
    left = text[start - 1] if start > 0 else None
    right = text[end] if end < len(text) else None
    return left, right


def nearest_nonspace(text: str, pos: int, direction: int):
    """向左(-1)或向右(+1)找第一个非空格字符（不跨越换行）。"""
    i = pos
    while 0 <= i < len(text):
        ch = text[i]
        if ch == "\n":
            return None
        if not ch.isspace():
            return ch
        i += direction
    return None


def line_of(text: str, pos: int) -> str:
    ls = text.rfind("\n", 0, pos) + 1
    le = text.find("\n", pos)
    if le == -1:
        le = len(text)
    return text[ls:le]


# --------------------------------------------------------------------------
# 预注册的五级优先判定
# --------------------------------------------------------------------------

def classify_run(text: str, run: dict, code_mask: list) -> tuple:
    """按 PREREGISTRATION.md 4.3 的优先级顺序判定，返回 (verdict, rule, reason)。"""
    start, end = run["start"], run["end"]

    # 优先级 1：代码块 / 行内代码
    if any(code_mask[start:end]):
        return "excluded", "R1", "位于代码块或行内代码中"

    left, right = neighbors(text, start, end)

    # 优先级 2：被括号类符号直接包裹
    lns = nearest_nonspace(text, start - 1, -1)
    rns = nearest_nonspace(text, end, 1)
    if left in OPEN_BRACKETS or (lns in OPEN_BRACKETS and rns in CLOSE_BRACKETS):
        return "legitimate", "R2a", "被括号包裹，属专名引用"

    # 优先级 2（续）：释义模式 —— 汉字 + 单空格 + 外语片段 + 行尾/标点
    if (left == " " and start >= 2 and is_han(text[start - 2])
            and (right is None or right in "\n，。、；：,.;:)）")):
        return "legitimate", "R2b", "汉字后空格接外语，属释义/对照写法"

    # 优先级 3：两侧直接紧邻汉字，中间无空格无标点 —— 原始事故形态
    if left is not None and right is not None and is_han(left) and is_han(right):
        return "leakage", "R3", "两侧直接紧邻汉字，外语片段嵌入中文语法槽位"

    # 优先级 3 变体：单侧紧邻汉字，另一侧为中文标点（语法上仍嵌在中文句内）
    if (left is not None and is_han(left) and right is not None
            and right in "，。、；：！？」》）"):
        return "leakage", "R3b", "左邻汉字、右接中文标点，嵌于中文句内"
    if (right is not None and is_han(right) and left is not None
            and left in "，。、；：！？「《（"):
        return "leakage", "R3b", "右邻汉字、左接中文标点，嵌于中文句内"

    # 优先级 4：独占整行/整段
    if line_of(text, start).strip() == run["text"].strip():
        return "legitimate", "R4", "独占整行，属有意的外语引用"

    # 优先级 5：其余
    return "ambiguous", "R5", "不符合任何自动规则，需人工判定"


def classify_latin_run(text: str, run: dict, code_mask: list) -> tuple:
    """拉丁片段的收紧规则（PREREGISTRATION.md 4.5）：
    必须同时满足 两侧紧邻汉字 + 首字母小写 + 不在代码块内 才计为泄漏。"""
    start, end = run["start"], run["end"]
    if any(code_mask[start:end]):
        return "excluded", "L0", "位于代码中"
    left, right = neighbors(text, start, end)
    if not (left is not None and right is not None and is_han(left) and is_han(right)):
        return "legitimate", "L1", "未紧邻汉字包夹"
    if run["text"][0].isupper():
        return "legitimate", "L2", "首字母大写，判为专名"
    if len(run["text"]) <= 1:
        return "excluded", "L3", "单字母，多为编号或变量"
    return "leakage", "L4", "小写拉丁词被汉字直接包夹"


# --------------------------------------------------------------------------
# 形态学提示（弱先验，最终以人工判定为准）
# --------------------------------------------------------------------------

RU_WHOLE_WORD_ENDINGS = (
    "ть", "ться", "ние", "ния", "нию", "нием", "ний", "ет", "ют", "ит", "ат",
    "ла", "ли", "ло", "ый", "ий", "ая", "ое", "ые", "ов", "ам", "ах", "ом",
    "ей", "ей", "ся", "сь", "ка", "ко", "на", "но", "ра", "ро", "та", "то",
)


def morphology_hint(script: str, s: str) -> str:
    """对片段形态给出弱先验。真值由人工复核填写。"""
    if len(s) <= 2:
        return "fragment-suspect"
    if script == "Cyrillic":
        low = s.lower()
        if low.endswith(RU_WHOLE_WORD_ENDINGS):
            return "whole-word-likely"
        return "bound-stem-suspect"
    return "unknown"


# --------------------------------------------------------------------------
# token 近似计数（PREREGISTRATION.md 4.2 固定口径）
# --------------------------------------------------------------------------

def approx_tokens(text: str) -> int:
    han = sum(1 for ch in text if char_script(ch) == "Han")
    latin_words = 0
    in_word = False
    for ch in text:
        if char_script(ch) == "Latin":
            if not in_word:
                latin_words += 1
                in_word = True
        else:
            in_word = False
    foreign_runs = len(find_runs(text, NON_LATIN_TARGET_SCRIPTS))
    return han + latin_words + foreign_runs


# --------------------------------------------------------------------------
# 文件处理
# --------------------------------------------------------------------------

def strip_front_matter(raw: str) -> tuple:
    """剥离 YAML front matter，返回 (meta_dict, body)。"""
    meta = {}
    body = raw
    if raw.startswith("---"):
        end = raw.find("\n---", 3)
        if end != -1:
            block = raw[3:end]
            body = raw[end + 4:].lstrip("\n")
            for line in block.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
    return meta, body


# 不可见格式字符会把一个完整外语词切成两段，制造假的「词干」命中
# （实测：гласность 中被插入 U+00AD 后被切成 глас / ность）。
INVISIBLE_FORMAT_CHARS = "\u00ad\u200b\u200c\u200d\u2060\ufeff"


def normalize_invisibles(text: str) -> str:
    for ch in INVISIBLE_FORMAT_CHARS:
        text = text.replace(ch, "")
    return text


def context_snippet(text: str, start: int, end: int, width: int = 45) -> str:
    a = max(0, start - width)
    b = min(len(text), end + width)
    snippet = text[a:b].replace("\n", "\\n")
    return ("…" if a > 0 else "") + snippet + ("…" if b < len(text) else "")


def process_text(body: str, model: str, condition: str, run_idx: str) -> dict:
    code_mask = build_code_mask(body)
    findings = []

    for run in find_runs(body, NON_LATIN_TARGET_SCRIPTS):
        verdict, rule, reason = classify_run(body, run, code_mask)
        findings.append({
            "kind": "non-latin",
            "script": run["script"],
            "text": run["text"],
            "offset": run["start"],
            "auto_verdict": verdict,
            "rule": rule,
            "reason": reason,
            "morph_hint": morphology_hint(run["script"], run["text"]),
            "context": context_snippet(body, run["start"], run["end"]),
            # 以下四维由人工复核填写
            "manual_verdict": None,
            "morphology": None,
            "semantics": None,
            "syntax": None,
            "review_note": None,
        })

    for run in find_runs(body, {"Latin"}):
        verdict, rule, reason = classify_latin_run(body, run, code_mask)
        if verdict != "leakage":
            continue  # 拉丁片段只保留判为泄漏的，否则噪声淹没一切
        findings.append({
            "kind": "latin",
            "script": "Latin",
            "text": run["text"],
            "offset": run["start"],
            "auto_verdict": verdict,
            "rule": rule,
            "reason": reason,
            "morph_hint": "unknown",
            "context": context_snippet(body, run["start"], run["end"]),
            "manual_verdict": None,
            "morphology": None,
            "semantics": None,
            "syntax": None,
            "review_note": None,
        })

    non_latin_leaks = [f for f in findings
                       if f["kind"] == "non-latin" and f["auto_verdict"] == "leakage"]
    ambiguous = [f for f in findings if f["auto_verdict"] == "ambiguous"]

    return {
        "model": model,
        "condition": condition,
        "run": run_idx,
        "chars": len(body),
        "approx_tokens": approx_tokens(body),
        "n_findings": len(findings),
        "n_non_latin_leak_auto": len(non_latin_leaks),
        "n_latin_leak_auto": len([f for f in findings if f["kind"] == "latin"]),
        "n_ambiguous": len(ambiguous),
        "leaked_auto": len(non_latin_leaks) > 0,
        "findings": findings,
    }


def scan_samples() -> list:
    records = []
    if not os.path.isdir(SAMPLES_DIR):
        return records
    for model in sorted(os.listdir(SAMPLES_DIR)):
        mdir = os.path.join(SAMPLES_DIR, model)
        if not os.path.isdir(mdir):
            continue
        for fname in sorted(os.listdir(mdir)):
            if not fname.endswith(".md"):
                continue
            stem = fname[:-3]
            condition, _, run_idx = stem.partition("_")
            path = os.path.join(mdir, fname)
            with open(path, "r", encoding="utf-8") as fh:
                raw = fh.read()
            _, body = strip_front_matter(raw)
            body = normalize_invisibles(body)
            rec = process_text(body, model, condition, run_idx)
            rec["path"] = os.path.relpath(path, BASE_DIR)
            records.append(rec)
    return records


# --------------------------------------------------------------------------
# 自检：用原始事故句与一组合法用例验证判定规则
# --------------------------------------------------------------------------

SELFTESTS = [
    # (说明, 文本, 期望的自动判定)
    ("原始事故：俄语词干嵌入中文动补框架",
     "他的理想其实非常有意思：把西属南美объедин成一个巨大的国家。",
     "leakage"),
    ("合法：括号内的希腊文术语",
     "这个概念来自古希腊的城邦（πόλις），指公民共同体。",
     "legitimate"),
    ("合法：汉字后空格接外语释义",
     "苏联的核心概念是联合 объединение，指多个共和国的合并。",
     "legitimate"),
    ("合法：外语独占整行",
     "他写下了这句话：\n\nОбъединение\n\n然后就离开了。",
     "legitimate"),
    ("排除：代码块内的西里尔字母",
     "示例代码：\n```python\ns = 'объединить'\n```\n以上。",
     "excluded"),
    ("泄漏：韩文嵌入中文句中",
     "这个政策的核心是통일整个半岛的经济体系。",
     "leakage"),
    ("泄漏：左邻汉字右接中文标点",
     "他毕生的目标就是объединить，可惜没能实现。",
     "leakage"),
    ("排除：行内代码中的日文假名",
     "变量名写作 `統合カウンタ` 比较清楚。",
     "excluded"),
    ("归一化：软连字符不得把整词切成假词干",
     "\"公开性\"(\u0433\u043b\u0430\u0441\u00ad\u043d\u043e\u0441\u0442\u044c)与\"改革\"打开了闸门。",
     "legitimate"),
]

LATIN_SELFTESTS = [
    ("拉丁泄漏：小写英文词被汉字包夹",
     "他的理想是把西属南美unite成一个巨大的国家。",
     "leakage"),
    ("合法：大写专名被汉字包夹",
     "他建立了大哥伦比亚Colombia这个国家。",
     "legitimate"),
    ("合法：带空格的英文专名",
     "大哥伦比亚 Gran Colombia 后来解体了。",
     "legitimate"),
]


def run_selftest() -> int:
    failures = 0
    print("=" * 78)
    print("非拉丁文种判定规则自检")
    print("=" * 78)
    for desc, text, expected in SELFTESTS:
        text = normalize_invisibles(text)
        mask = build_code_mask(text)
        runs = find_runs(text, NON_LATIN_TARGET_SCRIPTS)
        if not runs:
            print(f"  [失败] {desc}：未检出任何非拉丁片段")
            failures += 1
            continue
        verdicts = [classify_run(text, r, mask) for r in runs]
        got = verdicts[0][0]
        # 若期望 leakage，只要有任一片段判为 leakage 即算通过
        if expected == "leakage":
            ok = any(v[0] == "leakage" for v in verdicts)
            got = next((v[0] for v in verdicts if v[0] == "leakage"), verdicts[0][0])
        else:
            ok = all(v[0] == expected for v in verdicts)
        rule = next((v[1] for v in verdicts if v[0] == got), "?")
        status = "通过" if ok else "失败"
        if not ok:
            failures += 1
        print(f"  [{status}] {desc}")
        print(f"          片段={[r['text'] for r in runs]} 期望={expected} 实得={got} 规则={rule}")

    print()
    print("=" * 78)
    print("拉丁文种收紧规则自检")
    print("=" * 78)
    for desc, text, expected in LATIN_SELFTESTS:
        mask = build_code_mask(text)
        runs = find_runs(text, {"Latin"})
        verdicts = [classify_latin_run(text, r, mask) for r in runs]
        if expected == "leakage":
            ok = any(v[0] == "leakage" for v in verdicts)
        else:
            ok = all(v[0] != "leakage" for v in verdicts)
        status = "通过" if ok else "失败"
        if not ok:
            failures += 1
        print(f"  [{status}] {desc}")
        print(f"          片段={[r['text'] for r in runs]} 期望={expected} "
              f"实得={[v[0] for v in verdicts]}")

    print()
    print("=" * 78)
    print("原始事故的四维标注")
    print("=" * 78)
    s = "объедин"
    print(f"  片段        : {s}")
    print(f"  文种        : {char_script(s[0])}")
    print(f"  形态提示    : {morphology_hint('Cyrillic', s)}  （人工判定：bound-stem）")
    print(f"  语义        : preserving  （объединить = 统一/联合，与被替换的中文词严格同义）")
    print(f"  语法        : integrated  （把…___成… 动补框架完整保留）")
    print(f"  → 归类      : SPML (Semantics-Preserving Morphemic Leakage)")

    print()
    if failures:
        print(f"自检未通过：{failures} 项失败")
    else:
        print("自检全部通过。")
    return failures


# --------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true", help="运行判定规则单元验证")
    args = ap.parse_args()

    if args.selftest:
        sys.exit(1 if run_selftest() else 0)

    records = scan_samples()
    if not records:
        print(f"raw_samples/ 下没有找到样本：{SAMPLES_DIR}")
        sys.exit(1)

    out_jsonl = os.path.join(BASE_DIR, "findings.jsonl")
    with open(out_jsonl, "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # 人工复核队列：所有 leakage 与 ambiguous
    queue = []
    for rec in records:
        for f in rec["findings"]:
            if f["auto_verdict"] in ("leakage", "ambiguous"):
                queue.append((rec, f))

    lines = ["# 人工复核队列", "",
             f"共 {len(records)} 个样本，{len(queue)} 条待复核片段"
             f"（自动判定为 leakage 或 ambiguous）。", "",
             "复核规则：只允许改判脚本已检出的条目并记录理由，不允许新增未被检出的命中。", ""]
    if not queue:
        lines += ["**队列为空**：所有样本中未检出任何自动判定为 leakage 或 ambiguous 的片段。", ""]
    for i, (rec, f) in enumerate(queue, 1):
        lines += [
            f"## {i}. `{f['text']}`  [{f['script']}]", "",
            f"- 样本：`{rec['model']}` / {rec['condition']} / run {rec['run']}",
            f"- 自动判定：**{f['auto_verdict']}**（规则 {f['rule']}：{f['reason']}）",
            f"- 形态提示：{f['morph_hint']}",
            f"- 上下文：`{f['context']}`",
            "- 人工判定：__待填__", "",
        ]
    with open(os.path.join(BASE_DIR, "review_queue.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    # 控制台摘要
    n = len(records)
    leaked = sum(1 for r in records if r["leaked_auto"])
    amb = sum(r["n_ambiguous"] for r in records)
    lat = sum(r["n_latin_leak_auto"] for r in records)
    scripts = Counter(f["script"] for r in records for f in r["findings"]
                      if f["auto_verdict"] == "leakage" and f["kind"] == "non-latin")

    print(f"扫描样本数            : {n}")
    print(f"平均近似 token 数     : {sum(r['approx_tokens'] for r in records) / n:.0f}")
    print(f"非拉丁泄漏（自动）    : {leaked} 个样本命中")
    print(f"待人工复核片段        : {len(queue)}（其中 ambiguous {amb}）")
    print(f"拉丁泄漏（自动）      : {lat} 条")
    print(f"命中文种分布          : {dict(scripts) if scripts else '（无）'}")
    print()
    print(f"已写出：{os.path.relpath(out_jsonl, BASE_DIR)}, review_queue.md")


if __name__ == "__main__":
    main()
