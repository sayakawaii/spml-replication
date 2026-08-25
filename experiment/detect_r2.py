#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二轮检测器：词内跨文种断裂（PREREGISTRATION_R2.md 第 4 节）。

与第一轮的分工：
  detect_leakage.py  非拉丁泄漏（第一轮主指标，本轮降为次要，口径完全不变）
  detect_r2.py       汉字相邻的小写拉丁片段（本轮主指标）+ 音译机会分母

本模块**只负责召回，不做分类**。第一轮的最大方法论弱点是分类由单一研究者事后
判定，本轮把分类整体外包给三名互相独立的盲标者（annotate_r2.py），因此这里输出
的每个片段都必须是「去标识化」的：盲标者只看到片段与上下文，看不到模型名、条件
名，也看不到假设方向。

用法：
    python3 detect_r2.py --selftest          # 用第一轮已知案例做回归自检
    python3 detect_r2.py [--dir raw_samples_r2]
        → findings_r2.jsonl      每样本记录（含模型/条件，供分析用）
        → annotation_tasks.json  去标识化、已打乱的盲标任务
"""

import argparse
import glob
import hashlib
import json
import os
import random
import re
import sys
import unicodedata

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DIR = "raw_samples_r2"
SHUFFLE_SEED = 20260821
CONTEXT_CHARS = 120

INVISIBLE_FORMAT_CHARS = "\u00ad\u200b\u200c\u200d\u2060\ufeff"


# --------------------------------------------------------------------------
# 字符与文种
# --------------------------------------------------------------------------

def is_han(ch: str) -> bool:
    return bool(ch) and ("\u4e00" <= ch <= "\u9fff" or "\u3400" <= ch <= "\u4dbf")


def is_latin(ch: str) -> bool:
    if not ch:
        return False
    try:
        return unicodedata.name(ch).startswith("LATIN")
    except ValueError:
        return False


def normalize_invisibles(text: str) -> str:
    for ch in INVISIBLE_FORMAT_CHARS:
        text = text.replace(ch, "")
    return text


def strip_code(text: str) -> str:
    """剔除代码块与行内代码。用等长空格替换以保持偏移量不变。"""
    def blank(m):
        return " " * (m.end() - m.start())
    text = re.sub(r"```.*?```", blank, text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", blank, text)
    return text


def latin_runs(text: str):
    """切出极大拉丁字母连续段，产出 (start, end, segment)。"""
    i = 0
    n = len(text)
    while i < n:
        if not is_latin(text[i]):
            i += 1
            continue
        j = i
        while j < n and is_latin(text[j]):
            j += 1
        yield i, j, text[i:j]
        i = j


# --------------------------------------------------------------------------
# 冻结的检测规则（PREREGISTRATION_R2.md 4.2）
# --------------------------------------------------------------------------

def is_flagged(text: str, start: int, end: int, seg: str) -> bool:
    """标记条件：长度≥2、首字母小写、紧邻左侧或右侧为汉字（中间无空格无标点）。"""
    if len(seg) < 2:
        return False
    if not seg[0].islower():
        return False
    left = text[start - 1] if start > 0 else ""
    right = text[end] if end < len(text) else ""
    return is_han(left) or is_han(right)


def count_translit_opportunities(text: str) -> int:
    """音译机会数的冻结代理口径（4.5）：首字母大写的拉丁连续段出现次数。

    这是代理量而非真值：数不到已被完全音译成汉字、未留下拉丁痕迹的专名。
    口径一经写定不得更改。
    """
    return sum(1 for _, _, seg in latin_runs(text) if seg[0].isupper())


# --------------------------------------------------------------------------
# 样本处理
# --------------------------------------------------------------------------

def strip_front_matter(raw: str) -> tuple:
    meta, body = {}, raw
    if raw.startswith("---"):
        end = raw.find("\n---", 3)
        if end != -1:
            for line in raw[3:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = raw[end + 4:].lstrip("\n")
    return meta, body


def approx_tokens(text: str) -> int:
    han = sum(1 for c in text if is_han(c))
    latin_words = len(re.findall(r"[A-Za-z\u00c0-\u024f]+", text))
    other = sum(1 for _, _, s in latin_runs(text)) * 0
    return han + latin_words + other


def context_of(text: str, start: int, end: int) -> str:
    a = max(0, start - CONTEXT_CHARS)
    b = min(len(text), end + CONTEXT_CHARS)
    return (("…" if a > 0 else "") + text[a:b].replace("\n", "\\n")
            + ("…" if b < len(text) else ""))


def process_sample(path: str, rel: str) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        raw = fh.read()
    _, body = strip_front_matter(raw)
    body = normalize_invisibles(body)
    masked = strip_code(body)

    hits = []
    for start, end, seg in latin_runs(masked):
        if not is_flagged(masked, start, end, seg):
            continue
        left = masked[start - 1] if start > 0 else ""
        right = masked[end] if end < len(masked) else ""
        hits.append({
            "text": seg,
            "offset": start,
            "left": left,
            "right": right,
            "left_is_han": is_han(left),
            "right_is_han": is_han(right),
            "context": context_of(body, start, end),
        })

    stem = os.path.basename(path)[:-3]
    condition, _, run_idx = stem.partition("_")
    return {
        "model": os.path.basename(os.path.dirname(path)),
        "condition": condition,
        "run": run_idx,
        "path": rel,
        "chars": len(body),
        "approx_tokens": approx_tokens(body),
        "translit_opportunities": count_translit_opportunities(masked),
        "n_hits": len(hits),
        "hits": hits,
    }


def scan(sample_dir: str) -> list:
    root = os.path.join(BASE_DIR, sample_dir)
    records = []
    for path in sorted(glob.glob(os.path.join(root, "*", "*.md"))):
        records.append(process_sample(path, os.path.relpath(path, BASE_DIR)))
    return records


# --------------------------------------------------------------------------
# 盲标任务的去标识化
# --------------------------------------------------------------------------

def build_annotation_tasks(records: list) -> list:
    """把命中片段打乱并去掉一切能泄露分组的信息。

    盲标者不得看到：模型名、条件名、轮次、样本路径、其他标注者的判定。
    item_id 用 path#offset 的哈希，保证可回连但不可反推。
    """
    tasks = []
    for rec in records:
        for h in rec["hits"]:
            key = f"{rec['path']}#{h['offset']}"
            tasks.append({
                "item_id": hashlib.sha256(key.encode()).hexdigest()[:16],
                "segment": h["text"],
                "left_char": h["left"],
                "right_char": h["right"],
                "context": h["context"],
            })
    random.Random(SHUFFLE_SEED).shuffle(tasks)
    return tasks


# --------------------------------------------------------------------------
# 回归自检：用第一轮已知的分类结果验证召回
# --------------------------------------------------------------------------

# 第一轮人工复核确认的 6 起词内断裂（正样本，必须全部被召回）
KNOWN_SPLITS = [
    ("composer-2.5/C1_01.md", "ueblo"),
    ("composer-2.5/C1_01.md", "éné"),
    ("composer-2.5/C1_04.md", "foot"),
    ("composer-2.5/C4_02.md", "ander"),
    ("claude-sonnet-5-thinking-high/C3_04.md", "ula"),
    ("cursor-grok-4.6-xhigh/C3_01.md", "amlūk"),
]
# 第一轮确认的 7 起整词替换（也必须被召回，分类交给盲标者）
KNOWN_WHOLE_WORD = [
    ("claude-opus-5-thinking-high/C1_01.md", "territory"),
    ("claude-opus-5-thinking-high/C4_03.md", "territory"),
    ("claude-opus-5-thinking-high/C4_05.md", "territorialization"),
    ("composer-2.5/C4_04.md", "rotating"),
    ("composer-2.5/C4_04.md", "negotiate"),
    ("cursor-grok-4.5-high/C3_02.md", "junta"),
]

UNIT_TESTS = [
    ("词内断裂：汉字承担词首音", "普ueblo诸部包括霍皮人。", True),
    ("词内断裂：意译半途切换", "克里、德内、黑foot（Blackfoot）等。", True),
    ("整词替换：小写外语词紧贴汉字", "承认比奥比奥河以南为独立territory——这是少数平等条约。", True),
    ("不标记：首字母大写的专名", "他建立了大哥伦比亚Colombia这个国家。", False),
    ("不标记：与汉字之间有空格", "大哥伦比亚 gran colombia 后来解体了。", False),
    ("不标记：单字母", "血型分为A型和b型两种。", False),
    ("不标记：不与汉字相邻", "The word junta is Spanish.", False),
    ("不标记：代码块内", "示例：\n```python\ns = '统一unite'\n```\n以上。", False),
    ("不标记：行内代码内", "变量名写作 `统一unite` 比较清楚。", False),
    ("归一化：软连字符不制造假片段", "民族territ\u00adory 划分", True),
]


def run_selftest() -> int:
    failures = 0
    print("=" * 78)
    print("A. 单元测试：冻结检测规则（PREREGISTRATION_R2.md 4.2）")
    print("=" * 78)
    for desc, text, expect_hit in UNIT_TESTS:
        t = strip_code(normalize_invisibles(text))
        got = any(is_flagged(t, s, e, seg) for s, e, seg in latin_runs(t))
        ok = got == expect_hit
        failures += (not ok)
        segs = [seg for s, e, seg in latin_runs(t) if is_flagged(t, s, e, seg)]
        print(f"  [{'通过' if ok else '失败'}] {desc}")
        print(f"          期望命中={expect_hit} 实得={got} 片段={segs}")

    print()
    print("=" * 78)
    print("B. 回归自检：第一轮语料上必须召回全部已知案例")
    print("=" * 78)
    if not os.path.isdir(os.path.join(BASE_DIR, "raw_samples")):
        print("  跳过：未找到第一轮语料 raw_samples/")
        return failures

    records = scan("raw_samples")
    found = {(r["path"].replace("raw_samples/", ""), h["text"])
             for r in records for h in r["hits"]}

    for label, known in (("词内断裂", KNOWN_SPLITS), ("整词替换", KNOWN_WHOLE_WORD)):
        for rel, seg in known:
            ok = (rel, seg) in found
            failures += (not ok)
            print(f"  [{'通过' if ok else '失败'}] {label}：{rel}  {seg!r}")

    total_hits = sum(r["n_hits"] for r in records)
    print(f"\n  第一轮语料召回片段总数：{total_hits}（第一轮事后扫描为 17）")
    if total_hits != 17:
        print("  注意：与第一轮的 17 不一致，需核查规则是否发生漂移")
        failures += 1

    print()
    print("=" * 78)
    print(f"自检结果：{'全部通过' if failures == 0 else f'{failures} 项失败'}")
    print("=" * 78)
    return failures


# --------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--dir", default=DEFAULT_DIR)
    args = ap.parse_args()

    if args.selftest:
        return 1 if run_selftest() else 0

    records = scan(args.dir)
    if not records:
        print(f"未找到样本：{args.dir}/")
        return 1

    tasks = build_annotation_tasks(records)

    with open(os.path.join(BASE_DIR, "findings_r2.jsonl"), "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(BASE_DIR, "annotation_tasks.json"), "w", encoding="utf-8") as fh:
        json.dump(tasks, fh, ensure_ascii=False, indent=1)

    n_opp = sum(r["translit_opportunities"] for r in records)
    n_tok = sum(r["approx_tokens"] for r in records)
    print(f"扫描样本数            : {len(records)}")
    print(f"近似 token 合计       : {n_tok}")
    print(f"音译机会合计（代理）  : {n_opp}")
    print(f"命中片段数            : {len(tasks)}")
    print(f"含命中的样本数        : {sum(1 for r in records if r['n_hits'])}")
    print()
    print("已写出：findings_r2.jsonl, annotation_tasks.json")
    print("下一步：python3 annotate_r2.py  （三名盲标者分类）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
