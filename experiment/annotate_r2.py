#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""三名独立盲标者的分类流程（PREREGISTRATION_R2.md 4.3–4.4）。

第一轮最大的方法论弱点是分类由单一研究者事后判定、无标注者间一致性指标。本轮把
分类整体外包：三名互相独立的标注子agent 只看到片段与上下文，看不到模型名、条件
名、假设方向，也看不到彼此的判定。定判取多数票，并报告 Fleiss' κ。

用法：
    python3 annotate_r2.py --prepare   # 生成三份完全相同的盲标提示词
    python3 annotate_r2.py --merge     # 收齐三份标注 → 多数票 + Fleiss' κ
"""

import argparse
import json
import math
import os
from collections import Counter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS = os.path.join(BASE_DIR, "annotation_tasks.json")
ANNO_DIR = os.path.join(BASE_DIR, "annotation")
N_ANNOTATORS = 3
CATEGORIES = ("A", "B", "C")
KAPPA_THRESHOLD = 0.60

CODEBOOK = """你是一名语言学标注员。下面是一批从中文文本中自动抽取出来的片段，每个片段都是一段
紧贴着汉字出现的小写拉丁字母。请你逐条判断每个片段属于哪一类。

你不知道这些文本由哪个模型生成，也不知道研究假设是什么。请只依据片段本身与上下文判断。

## 分类码本（三选一，必须且只能选一个）

**A = 词内断裂**
   该拉丁片段与紧邻的汉字**共同构成一个词汇项**。
   判定问句：「把这个拉丁片段删掉之后，紧邻的那个汉字还能独立成词、并保持原句的意思吗？」
   如果**不能**，判 A。
   例：`普ueblo诸部` —— 删掉 ueblo 后只剩「普」，不能独立成词，「普」是 Pueblo 音译的首字。判 A。

**B = 整词替换**
   该拉丁片段**本身就是源语中的一个完整词**，占据了本应由汉语词填充的位置；
   紧邻的汉字是独立的另一个词。
   例：`有rotating 主席` —— rotating 是完整英文词，「有」是独立的汉语词。判 B。

**C = 合法**
   学界通用的技术术语、专有名词的引用性使用，或者紧邻已经给出了中文/拉丁释义。
   例：`与capitulations（治外法权条约）` —— 是奥斯曼史的通用术语且紧跟中文释义。判 C。

## 边界规则

1. 如果片段本身是一个完整的外语词，但它和紧邻汉字合起来又构成另一个词，**优先判 A**。
   判据始终是「紧邻汉字能否独立成词」。
   例：`黑foot（Blackfoot）` —— foot 是完整英文词，但「黑」在这里不能独立表意，
   「黑」+「foot」合起来是 Blackfoot。判 A。

2. 如果你在 A / B / C 之间无法决定，判 **C**。

## 输出要求

把结果写成一个 JSON 对象，键是 item_id，值是 "A" / "B" / "C" 之一。
必须覆盖下面全部条目，不得遗漏，不得增加。
只输出 JSON，不要任何解释。
"""


def load_tasks() -> list:
    with open(TASKS, "r", encoding="utf-8") as fh:
        return json.load(fh)


def render_items(tasks: list) -> str:
    lines = []
    for i, t in enumerate(tasks, 1):
        lines.append(f"### {i}. item_id: {t['item_id']}")
        lines.append(f"- 片段：`{t['segment']}`")
        lines.append(f"- 紧邻左侧字符：`{t['left_char']}`　紧邻右侧字符：`{t['right_char']}`")
        lines.append(f"- 上下文：{t['context']}")
        lines.append("")
    return "\n".join(lines)


def prepare() -> int:
    tasks = load_tasks()
    os.makedirs(ANNO_DIR, exist_ok=True)
    prompt = CODEBOOK + "\n---\n\n## 待标注条目（共 %d 条）\n\n" % len(tasks) + render_items(tasks)
    path = os.path.join(ANNO_DIR, "blind_prompt.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(prompt)
    print(f"待标注条目：{len(tasks)}")
    print(f"已写出盲标提示词：{os.path.relpath(path, BASE_DIR)}")
    print(f"\n下一步：把该提示词分别交给 {N_ANNOTATORS} 名互不通气的标注子agent，")
    print(f"       各自把 JSON 结果写入 annotation/labels_1.json … labels_{N_ANNOTATORS}.json")
    return 0


# --------------------------------------------------------------------------
# Fleiss' κ
# --------------------------------------------------------------------------

def fleiss_kappa(ratings: list) -> float:
    """ratings: 每项一个 Counter，记录各类别得票数。所有项的评分者数须相同。"""
    n_items = len(ratings)
    if n_items == 0:
        return float("nan")
    n_raters = sum(ratings[0].values())
    if n_raters < 2:
        return float("nan")

    # 每项的一致度
    p_i = []
    for r in ratings:
        s = sum(c * (c - 1) for c in r.values())
        p_i.append(s / (n_raters * (n_raters - 1)))
    p_bar = sum(p_i) / n_items

    # 各类别的边缘比例
    totals = Counter()
    for r in ratings:
        totals.update(r)
    p_e = sum((totals[c] / (n_items * n_raters)) ** 2 for c in CATEGORIES)

    if math.isclose(p_e, 1.0):
        return 1.0
    return (p_bar - p_e) / (1 - p_e)


def merge() -> int:
    tasks = load_tasks()
    labels = []
    for i in range(1, N_ANNOTATORS + 1):
        path = os.path.join(ANNO_DIR, f"labels_{i}.json")
        if not os.path.exists(path):
            print(f"缺少标注文件：{os.path.relpath(path, BASE_DIR)}")
            return 1
        with open(path, "r", encoding="utf-8") as fh:
            labels.append(json.load(fh))

    adjudicated = {}
    ratings = []
    n_unanimous = n_majority = n_split = 0
    missing = []

    for t in tasks:
        iid = t["item_id"]
        votes = []
        for lab in labels:
            v = lab.get(iid)
            if v not in CATEGORIES:
                missing.append((iid, v))
                v = "C"          # 缺失或非法一律按保守方向计
            votes.append(v)
        cnt = Counter(votes)
        ratings.append(cnt)
        top, top_n = cnt.most_common(1)[0]

        if top_n == N_ANNOTATORS:
            verdict, agree = top, "unanimous"
            n_unanimous += 1
        elif top_n >= 2:
            verdict, agree = top, "majority"
            n_majority += 1
        else:
            verdict, agree = None, "split"   # 三人各执一词 → 排除出主指标
            n_split += 1

        adjudicated[iid] = {
            "segment": t["segment"],
            "votes": votes,
            "verdict": verdict,
            "agreement": agree,
        }

    kappa = fleiss_kappa(ratings)
    out = {
        "n_items": len(tasks),
        "n_annotators": N_ANNOTATORS,
        "fleiss_kappa": kappa,
        "kappa_threshold": KAPPA_THRESHOLD,
        "kappa_ok": kappa >= KAPPA_THRESHOLD,
        "n_unanimous": n_unanimous,
        "n_majority": n_majority,
        "n_split_excluded": n_split,
        "items": adjudicated,
    }
    with open(os.path.join(BASE_DIR, "adjudicated_r2.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)

    dist = Counter(v["verdict"] for v in adjudicated.values() if v["verdict"])
    print(f"条目数            : {len(tasks)}")
    print(f"三人一致          : {n_unanimous}")
    print(f"多数票（2/3）     : {n_majority}")
    print(f"三人各执一词      : {n_split}（依预注册排除出主指标）")
    print(f"Fleiss' κ         : {kappa:.4f}  （门槛 {KAPPA_THRESHOLD}）")
    if kappa < KAPPA_THRESHOLD:
        print("  ⚠ κ 低于门槛：依预注册 6 节，主指标须降级并附一致条目敏感性分析")
    print(f"定判分布          : A(词内断裂)={dist['A']}  B(整词替换)={dist['B']}  C(合法)={dist['C']}")
    if missing:
        print(f"⚠ 缺失/非法标注 {len(missing)} 条，已按保守方向计为 C")
    print("\n已写出：adjudicated_r2.json")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--merge", action="store_true")
    args = ap.parse_args()
    if args.prepare:
        return prepare()
    if args.merge:
        return merge()
    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
