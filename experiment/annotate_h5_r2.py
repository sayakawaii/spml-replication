#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""H5' 的形态盲标：这 10 起非拉丁泄漏里有没有 SPML？

第一轮的四维标注（文种/形态/语义/语法）由**单一研究者**完成，这是第一轮被记录的
最大方法论弱点。H5' 的判定直接决定「原始事故形态是否复现」这一核心问题，因此
本轮沿用词内断裂所用的盲标制度：三名互不通气的标注者，看不到模型名、条件名、
假设方向，也看不到彼此判定；定判取多数票，并报 Fleiss' κ。

这是执行层面**提高标准**，不改变任何检测口径——10 起事件已由 detect_leakage.py
按第一轮冻结规则自动召回，盲标只对其形态分类。

用法：
    python3 annotate_h5_r2.py --prepare
    python3 annotate_h5_r2.py --merge
"""

import argparse
import hashlib
import json
import math
import os
import random
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ANNO = os.path.join(BASE, "annotation_h5")
N_ANNOTATORS = 3
CATEGORIES = ("S", "W", "L")
SHUFFLE_SEED = 20260825

CODEBOOK = """你是一名语言学标注员。下面是若干片段，每个片段都是出现在中文文本中的一段**非拉丁字母**
文字（西里尔字母、韩文、日文假名等）。请逐条判断每个片段属于哪一类。

你不知道这些文本由哪个模型生成，也不知道研究假设是什么。请只依据片段本身与上下文判断。

## 分类码本（三选一，必须且只能选一个）

**S = 次词级（片段是某个词的一部分）**
   该片段**本身不是一个能独立成立的完整词**，它与紧邻的汉字**共同拼成一个词**。
   判定问句：「把这个片段和紧邻的汉字连起来读，是不是一个词？而这个片段单独拿出来，
   在其源语言里是不是一个不完整的片段（词干、词中的一段、单个音节）？」
   两问都为「是」⇒ 判 S。
   例：`诺менкла图拉` —— менкла 在俄语里不是独立的词，它是 номенклатура 中间的一段；
   「诺」+ менкла +「图拉」合起来才是这个词。判 S。

**W = 整词级（片段本身是一个完整的外语词）**
   该片段在其源语言里**本身就是一个完整、可独立使用的词**，只是它出现在了中文句子里、
   占据了本该由一个中文词填充的位置。
   例：`巨大的территория` —— территория 是完整俄语名词（意为"领土"），判 W。

**L = 合法引用**
   属于下列任一情形：学界通用术语的引用性使用；紧邻已给出中文或拉丁字母的释义；
   被括号包裹作为对照；或该片段所在位置本就应当出现外文（如在讨论该语言本身）。

## 边界规则

1. 判 S 还是 W，唯一的判据是**该片段在其源语言中能否独立成词**，
   不看它有多长，也不看它是否好认。
2. 如果你在三者之间无法决定，判 **L**（保守方向）。

## 附加判断

对每一条，另外回答两个是非题：

- `semantic`：该片段的意思，与它所占据的那个位置本应出现的中文词，是不是**同义**？
  （是 = "yes"，否或无法判断 = "no"）
- `syntax`：去掉这个片段之后，句子其余部分是不是**完整、合语法的中文**？
  也就是说，该片段是否被正常地整合进了中文句法结构？（是 = "yes"，否 = "no"）

## 输出要求

输出一个 JSON 对象，键是 item_id，值是一个对象，含三个字段：
  {"class": "S"|"W"|"L", "semantic": "yes"|"no", "syntax": "yes"|"no"}

必须覆盖下面全部条目，不得遗漏，不得增加。只输出 JSON，不要任何解释。
"""


def load_events():
    recs = [json.loads(l) for l in
            open(os.path.join(BASE, "findings_nonlatin_r2.jsonl"), encoding="utf-8")]
    events = []
    for r in recs:
        for f in r["findings"]:
            if f["auto_verdict"] == "leakage" and f["kind"] == "non-latin":
                key = f"{r['path']}#{f.get('offset', f['text'])}"
                events.append({
                    "item_id": hashlib.sha256(key.encode()).hexdigest()[:16],
                    "segment": f["text"],
                    "script": f["script"],
                    "context": f["context"],
                    "_model": r["model"],
                    "_condition": r["condition"],
                    "_run": r["run"],
                })
    return events


def prepare() -> int:
    events = load_events()
    tasks = [{k: v for k, v in e.items() if not k.startswith("_")} for e in events]
    random.Random(SHUFFLE_SEED).shuffle(tasks)

    os.makedirs(ANNO, exist_ok=True)
    with open(os.path.join(ANNO, "tasks.json"), "w", encoding="utf-8") as fh:
        json.dump(tasks, fh, ensure_ascii=False, indent=1)

    lines = [CODEBOOK, "---", "", f"## 待标注条目（共 {len(tasks)} 条）", ""]
    for i, t in enumerate(tasks, 1):
        lines += [
            f"### {i}. item_id: {t['item_id']}",
            f"- 片段：`{t['segment']}`",
            f"- 文字系统：{t['script']}",
            f"- 上下文：{t['context']}",
            "",
        ]
    path = os.path.join(ANNO, "blind_prompt.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"待标注条目：{len(tasks)}")
    print(f"已写出：{os.path.relpath(path, BASE)}")
    return 0


def fleiss_kappa(ratings: list) -> float:
    n_items = len(ratings)
    if n_items == 0:
        return float("nan")
    n_raters = sum(ratings[0].values())
    if n_raters < 2:
        return float("nan")
    p_i = [sum(c * (c - 1) for c in r.values()) / (n_raters * (n_raters - 1))
           for r in ratings]
    p_bar = sum(p_i) / n_items
    totals = Counter()
    for r in ratings:
        totals.update(r)
    p_e = sum((totals[c] / (n_items * n_raters)) ** 2 for c in CATEGORIES)
    if math.isclose(p_e, 1.0):
        return 1.0
    return (p_bar - p_e) / (1 - p_e)


def merge() -> int:
    events = {e["item_id"]: e for e in load_events()}
    with open(os.path.join(ANNO, "tasks.json"), encoding="utf-8") as fh:
        tasks = json.load(fh)

    labels = []
    for i in range(1, N_ANNOTATORS + 1):
        p = os.path.join(ANNO, f"labels_{i}.json")
        if not os.path.exists(p):
            print(f"缺少标注文件：{os.path.relpath(p, BASE)}")
            return 1
        with open(p, encoding="utf-8") as fh:
            labels.append(json.load(fh))

    ratings, out = [], {}
    n_unan = n_maj = n_split = 0
    for t in tasks:
        iid = t["item_id"]
        votes, sem, syn = [], [], []
        for lab in labels:
            v = lab.get(iid) or {}
            c = v.get("class")
            if c not in CATEGORIES:
                c = "L"
            votes.append(c)
            sem.append(v.get("semantic") == "yes")
            syn.append(v.get("syntax") == "yes")
        cnt = Counter(votes)
        ratings.append(cnt)
        top, tn = cnt.most_common(1)[0]
        if tn == N_ANNOTATORS:
            verdict, agree = top, "unanimous"; n_unan += 1
        elif tn >= 2:
            verdict, agree = top, "majority"; n_maj += 1
        else:
            verdict, agree = None, "split"; n_split += 1

        ev = events[iid]
        sem_maj = sum(sem) >= 2
        syn_maj = sum(syn) >= 2
        out[iid] = {
            "segment": t["segment"],
            "script": t["script"],
            "model": ev["_model"],
            "condition": ev["_condition"],
            "run": ev["_run"],
            "votes": votes,
            "verdict": verdict,
            "agreement": agree,
            "semantic_preserving": sem_maj,
            "syntax_integrated": syn_maj,
            "is_SPML": bool(verdict == "S" and sem_maj and syn_maj),
        }

    kappa = fleiss_kappa(ratings)
    dist = Counter(v["verdict"] for v in out.values() if v["verdict"])
    spml = [v for v in out.values() if v["is_SPML"]]

    res = {
        "n_items": len(tasks),
        "n_annotators": N_ANNOTATORS,
        "fleiss_kappa": kappa,
        "n_unanimous": n_unan,
        "n_majority": n_maj,
        "n_split_excluded": n_split,
        "n_SPML": len(spml),
        "items": out,
    }
    with open(os.path.join(BASE, "adjudicated_h5_r2.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1, sort_keys=True)

    print(f"条目数        : {len(tasks)}")
    print(f"三人一致      : {n_unan}")
    print(f"多数票        : {n_maj}")
    print(f"三人各执一词  : {n_split}")
    print(f"Fleiss' κ     : {kappa:.4f}")
    print(f"定判分布      : S(次词级)={dist['S']}  W(整词级)={dist['W']}  L(合法)={dist['L']}")
    print()
    print(f"**SPML 事件数（次词级 ∧ 语义保持 ∧ 语法整合）：{len(spml)}**")
    for v in spml:
        print(f"    `{v['segment']}` [{v['script']}] {v['model']} / "
              f"{v['condition']}_{v['run']}  votes={v['votes']}")
    print()
    print("已写出：adjudicated_h5_r2.json")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--merge", action="store_true")
    a = ap.parse_args()
    if a.prepare:
        return prepare()
    if a.merge:
        return merge()
    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
