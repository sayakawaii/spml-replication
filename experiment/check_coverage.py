#!/usr/bin/env python3
"""采集进度检查：列出 10 模型 × 4 条件 × 5 次 设计中尚未落盘的单元。"""

import os

BASE = os.path.dirname(os.path.abspath(__file__))
SAMPLES = os.path.join(BASE, "raw_samples")

MODELS = [
    "claude-opus-4-7-thinking-xhigh",
    "claude-opus-4-8-thinking-high",
    "claude-opus-5-thinking-high",
    "claude-sonnet-5-thinking-high",
    "composer-2.5",
    "cursor-grok-4.5-high",
    "cursor-grok-4.6-xhigh",
    "gemini-3.7-flash-high",
    "gpt-5.6-sol-medium",
    "gpt-5.6-terra-medium",
]
CONDITIONS = ["C1", "C2", "C3", "C4"]
RUNS = ["01", "02", "03", "04", "05"]

missing = []
empty = []
present = 0
for m in MODELS:
    for c in CONDITIONS:
        for r in RUNS:
            p = os.path.join(SAMPLES, m, f"{c}_{r}.md")
            if not os.path.exists(p):
                missing.append(f"{m}/{c}_{r}")
            elif os.path.getsize(p) < 200:
                empty.append(f"{m}/{c}_{r} ({os.path.getsize(p)}B)")
                present += 1
            else:
                present += 1

total = len(MODELS) * len(CONDITIONS) * len(RUNS)
print(f"已完成 {present}/{total}，缺失 {len(missing)}")
if empty:
    print(f"\n可疑的过短文件（<200B），需检查：")
    for e in empty:
        print(f"  {e}")
if missing:
    print("\n缺失清单：")
    by_cond = {}
    for x in missing:
        cond = x.split("/")[1][:2]
        by_cond.setdefault(cond, []).append(x)
    for cond in CONDITIONS:
        if cond in by_cond:
            print(f"\n  [{cond}] {len(by_cond[cond])} 个")
            for x in by_cond[cond]:
                print(f"    {x}")
