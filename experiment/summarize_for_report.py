#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""报告用的描述性汇总。

**不含任何假设检验**，也不触及 analyze_r2.py 的口径。定判已由 annotate_r2.py 完成，
本脚本只是把 adjudicated_r2.json 的结果按模型/条件重新排列，并抽取代表性实例，
供 TEST_REPORT_R2.md 引用。
"""

import hashlib
import json
import os
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE, "adjudicated_r2.json"), encoding="utf-8") as fh:
    adj = json.load(fh)["items"]

records = []
with open(os.path.join(BASE, "findings_r2.jsonl"), encoding="utf-8") as fh:
    for line in fh:
        records.append(json.loads(line))

# item_id 由 detect_r2.py 按 sha256("path#offset")[:16] 生成，此处按同法回连
meta = {}
for r in records:
    for h in r.get("hits", []):
        key = f"{r['path']}#{h['offset']}"
        iid = hashlib.sha256(key.encode()).hexdigest()[:16]
        meta[iid] = {
            "model": r["model"],
            "condition": r["condition"],
            "run": r["run"],
            "segment": h["text"],
            "left": h.get("left", ""),
            "right": h.get("right", ""),
            "context": h.get("context", ""),
        }

by_verdict = defaultdict(list)
for iid, v in adj.items():
    if v["verdict"] and iid in meta:
        by_verdict[v["verdict"]].append((iid, meta[iid]))

print("=" * 78)
print("B 类（整词替换）按模型：事件数 / 涉及样本数")
print("=" * 78)
b_model_events = Counter()
b_model_samples = defaultdict(set)
for iid, m in by_verdict["B"]:
    b_model_events[m["model"]] += 1
    b_model_samples[m["model"]].add((m["condition"], m["run"]))
for mdl, n in b_model_events.most_common():
    print(f"  {mdl:36s} 事件 {n:3d}   样本 {len(b_model_samples[mdl]):3d}")

print()
print("B 类按条件：")
b_cond = Counter(m["condition"] for _, m in by_verdict["B"])
for c in sorted(b_cond):
    print(f"  {c}  事件 {b_cond[c]:3d}")

print()
print("=" * 78)
print("A 类（词内断裂）按模型 × 条件：事件数")
print("=" * 78)
a_cell = Counter((m["model"], m["condition"]) for _, m in by_verdict["A"])
models = sorted({m for m, _ in a_cell})
conds = ["C1", "C2", "C3", "C4", "C5"]
print(f"  {'模型':36s}" + "".join(f"{c:>6s}" for c in conds) + "   合计")
for mdl in models:
    row = [a_cell.get((mdl, c), 0) for c in conds]
    print(f"  {mdl:36s}" + "".join(f"{v:6d}" for v in row) + f"{sum(row):8d}")

print()
print("=" * 78)
print("A 类代表性实例（每模型取前若干条，展示片段与紧邻字符）")
print("=" * 78)
shown = Counter()
for iid, m in sorted(by_verdict["A"], key=lambda x: (x[1]["model"], x[1]["condition"])):
    if shown[m["model"]] >= 6:
        continue
    shown[m["model"]] += 1
    ctx = m["context"].replace("\n", " ")
    seg = m["segment"]
    i = ctx.find(seg)
    win = ctx[max(0, i - 14): i + len(seg) + 14] if i >= 0 else ctx[:40]
    print(f"  [{m['model'][:22]:22s} {m['condition']}_{m['run']}] "
          f"{m['left']}|{seg}|{m['right']}   …{win}…")

print()
print("=" * 78)
print("A 类：C5 与 A 臂（C1–C4）的分模型对比，样本级")
print("=" * 78)
a_samples = defaultdict(set)
for _, m in by_verdict["A"]:
    a_samples[m["model"]].add((m["condition"], m["run"]))
allm = sorted({r["model"] for r in records})
print(f"  {'模型':36s}{'A臂 断裂样本/144':>20s}{'C5 断裂样本/36':>18s}")
for mdl in allm:
    arm_a = sum(1 for c, _ in a_samples[mdl] if c != "C5")
    arm_b = sum(1 for c, _ in a_samples[mdl] if c == "C5")
    print(f"  {mdl:36s}{arm_a:14d}/144{arm_b:14d}/36")
