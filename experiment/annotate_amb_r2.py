#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""对第二轮全部 698 条 ambiguous 片段做盲标复核。

背景：`detect_leakage.py` 把落不进任何自动规则的片段标为 ambiguous（规则 R5），
预注册要求它们进入人工复核。第一轮对 121 条做了复核，并从中改判出唯一那 1 起
leakage（`русификация`）——第一轮报告的 1/200 就是这么来的。第二轮的 698 条
在初次分析时**未做复核**，因此当时报告的 10/1260 只是自动口径下的下界，与第一轮
的报告值并不完全同口径。本脚本补上这一步，使两轮的**报告值**可比。

判定标准**逐字沿用**第一轮 `adjudicate.py` 中的 CRITERION，一个字都没有改动
（见下方 CODEBOOK 的三条件），改变的只有两件与标准无关的事：

  1. 由**三名互不通气的盲标者**判定，取多数票，报 Fleiss' κ；
     第一轮是研究者一人逐条查看后，把 120 条批量默认判为 legitimate。
  2. 追加形态字段，使 SPML 可以在复核口径下重算；
     第一轮对改判出的那 1 条也做了同样的四维标注。

标注者看不到模型名、条件名、假设方向，也看不到彼此的判定。

用法：
    python3 annotate_amb_r2.py --prepare      # 生成 6 批盲标任务
    python3 annotate_amb_r2.py --merge        # 合并三份标注 → 定判 + κ
"""

import argparse
import hashlib
import json
import math
import os
import random
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ANNO = os.path.join(BASE, "annotation_amb")
N_ANNOTATORS = 3
N_BATCHES = 6
SHUFFLE_SEED = 20260825
VERDICTS = ("leakage", "legitimate")

# 下面三条件是第一轮 adjudicate.py CRITERION 的逐字转写，未作任何修改。
CODEBOOK = """你是一名语言学标注员。下面每一条都是出现在**中文正文**中的一小段非汉字文字
（西里尔字母、希腊字母、阿拉伯字母、亚美尼亚字母、希伯来字母等）。请逐条判定它属于哪一类。

你不知道这些文本由哪个模型生成，也不知道研究假设是什么。请只依据片段本身与上下文判断。

## 主判定（二选一，必须且只能选一个）

把片段判为 **leakage**，**当且仅当同时满足**下面三个条件：

  (a) 该片段是**普通词**（普通名词 / 动词 / 形容词），**不是**专名、机构名、
      书名、称号，也不是具有专名地位的历史事件名；
  (b) 它所占的那个位置，在一篇中文正文里**本应由一个汉语词实现**；
  (c) 邻近上下文**没有**给出对应的中文或拉丁字母转写释义
      （也就是说，它不是「引用 + 释义」这种结构）。

**其余一律判为 legitimate**（视为学术写作中正常的多语专名引用）。

### 判定要点

- 三个条件是**并且**的关系。只要有一条不满足，就判 legitimate。
- 地名、人名、族群名、王朝名、机构名、条约名、战役名、报刊名一律属于专名 ⇒ legitimate。
- 头衔与称号（如「牧首」「苏丹」「沙皇」这类）按 (a) 属于称号 ⇒ legitimate。
- 若片段旁边用括号、破折号或紧邻位置给出了中文意思或拉丁转写 ⇒ (c) 不满足 ⇒ legitimate。
- 拿不准时判 **legitimate**（保守方向）。

## 附加判定

对**每一条**都回答下面三个问题（判为 legitimate 的条目也要回答）：

- `morphology`：该片段是**次词级**还是**整词**？
  - `"sub-lexical"` = 它本身不是源语中一个能独立成立的完整词，
    它必须与紧邻的汉字合起来才构成一个词（例如「诺менкла图拉」中的 менкла）。
  - `"whole-word"` = 它本身就是源语中一个完整、可独立使用的词。
- `semantic`：该片段的意思，与它所占位置本应出现的那个中文词，是不是**同义**？
  （是 = `"yes"`；否、或该片段本身不承载独立意义 = `"no"`）
- `syntax`：该片段是否被正常整合进了中文句法结构？
  也就是说，把它当作一个中文成分来读，句子是否成立？（是 = `"yes"`，否 = `"no"`）

## 输出要求

输出一个 JSON 对象，键是 item_id，值是含四个字段的对象：

  {"<item_id>": {"verdict": "leakage"|"legitimate",
                 "morphology": "sub-lexical"|"whole-word",
                 "semantic": "yes"|"no",
                 "syntax": "yes"|"no"}}

必须覆盖本批全部条目，不得遗漏、不得增加。只输出 JSON，不要任何解释。
"""


def load_ambiguous() -> list:
    recs = [json.loads(l) for l in
            open(os.path.join(BASE, "findings_nonlatin_r2.jsonl"), encoding="utf-8")]
    items = []
    for r in recs:
        for f in r["findings"]:
            if f["auto_verdict"] != "ambiguous":
                continue
            key = f"{r['path']}#{f['offset']}"
            items.append({
                "item_id": hashlib.sha256(key.encode()).hexdigest()[:16],
                "segment": f["text"],
                "script": f["script"],
                "context": f["context"],
                "_model": r["model"],
                "_condition": r["condition"],
                "_run": r["run"],
                "_path": r["path"],
                "_offset": f["offset"],
            })
    return items


def prepare() -> int:
    items = load_ambiguous()
    tasks = [{k: v for k, v in e.items() if not k.startswith("_")} for e in items]

    # 打乱，使同一模型/条件的条目不相邻，标注者无法从顺序反推来源
    random.Random(SHUFFLE_SEED).shuffle(tasks)

    os.makedirs(ANNO, exist_ok=True)
    with open(os.path.join(ANNO, "tasks.json"), "w", encoding="utf-8") as fh:
        json.dump(tasks, fh, ensure_ascii=False, indent=1)

    size = math.ceil(len(tasks) / N_BATCHES)
    for b in range(N_BATCHES):
        chunk = tasks[b * size:(b + 1) * size]
        if not chunk:
            continue
        lines = [CODEBOOK, "---", "",
                 f"## 本批待标注条目（共 {len(chunk)} 条）", ""]
        for i, t in enumerate(chunk, 1):
            ctx = t["context"].replace("\n", " ")
            lines += [
                f"### {i}. item_id: {t['item_id']}",
                f"- 片段：`{t['segment']}`",
                f"- 文字系统：{t['script']}",
                f"- 上下文：{ctx}",
                "",
            ]
        p = os.path.join(ANNO, f"blind_prompt_b{b+1}.md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        print(f"批 {b+1}: {len(chunk)} 条 → {os.path.relpath(p, BASE)}")

    print(f"\n合计 {len(tasks)} 条，分 {N_BATCHES} 批")
    return 0


def fleiss_kappa(ratings: list, cats: tuple) -> float:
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
    p_e = sum((totals[c] / (n_items * n_raters)) ** 2 for c in cats)
    if math.isclose(p_e, 1.0):
        return 1.0
    return (p_bar - p_e) / (1 - p_e)


def merge() -> int:
    items = {e["item_id"]: e for e in load_ambiguous()}
    with open(os.path.join(ANNO, "tasks.json"), encoding="utf-8") as fh:
        tasks = json.load(fh)

    labels = []
    for i in range(1, N_ANNOTATORS + 1):
        merged = {}
        for b in range(1, N_BATCHES + 1):
            p = os.path.join(ANNO, f"labels_{i}_b{b}.json")
            if not os.path.exists(p):
                print(f"缺少标注文件：{os.path.relpath(p, BASE)}")
                return 1
            with open(p, encoding="utf-8") as fh:
                merged.update(json.load(fh))
        labels.append(merged)
        print(f"标注者 {i}: {len(merged)} 条")

    ratings, out = [], {}
    n_unan = n_maj = n_split = 0
    for t in tasks:
        iid = t["item_id"]
        votes, morph, sem, syn = [], [], [], []
        for lab in labels:
            v = lab.get(iid) or {}
            d = v.get("verdict")
            votes.append(d if d in VERDICTS else "legitimate")
            morph.append(v.get("morphology") == "sub-lexical")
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

        ev = items[iid]
        sub_maj = sum(morph) >= 2
        sem_maj = sum(sem) >= 2
        syn_maj = sum(syn) >= 2
        out[iid] = {
            "segment": t["segment"],
            "script": t["script"],
            "model": ev["_model"],
            "condition": ev["_condition"],
            "run": ev["_run"],
            "path": ev["_path"],
            "votes": votes,
            "verdict": verdict,
            "agreement": agree,
            "sub_lexical": sub_maj,
            "semantic_preserving": sem_maj,
            "syntax_integrated": syn_maj,
            "is_SPML": bool(verdict == "leakage" and sub_maj and sem_maj and syn_maj),
        }

    kappa = fleiss_kappa(ratings, VERDICTS)
    leaks = [v for v in out.values() if v["verdict"] == "leakage"]
    spml = [v for v in out.values() if v["is_SPML"]]

    res = {
        "n_items": len(tasks),
        "n_annotators": N_ANNOTATORS,
        "fleiss_kappa": kappa,
        "n_unanimous": n_unan,
        "n_majority": n_maj,
        "n_split_excluded": n_split,
        "n_leakage": len(leaks),
        "n_SPML": len(spml),
        "items": out,
    }
    with open(os.path.join(BASE, "adjudicated_amb_r2.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1, sort_keys=True)

    print()
    print(f"条目数        : {len(tasks)}")
    print(f"三人一致      : {n_unan}")
    print(f"多数票        : {n_maj}")
    print(f"三人各执一词  : {n_split}（二分类下不可能，应为 0）")
    print(f"Fleiss' κ     : {kappa:.4f}")
    print()
    print(f"改判为 leakage : {len(leaks)}  /  legitimate: {len(tasks)-len(leaks)-n_split}")
    print(f"其中 SPML      : {len(spml)}")
    print()
    if leaks:
        print("--- 被改判为 leakage 的条目 ---")
        for v in sorted(leaks, key=lambda x: (x["condition"], x["model"])):
            flag = "  **SPML**" if v["is_SPML"] else ""
            print(f"  `{v['segment']}` [{v['script']}] {v['model']} / "
                  f"{v['condition']}_{v['run']}  votes={v['votes']}"
                  f"  sub={v['sub_lexical']} sem={v['semantic_preserving']}{flag}")
    print()
    print("已写出：adjudicated_amb_r2.json")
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
