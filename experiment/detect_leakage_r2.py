#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""H5'（继承指标）：对第二轮语料运行第一轮的非拉丁泄漏检测器。

PREREGISTRATION_R2.md 第 4.6 节规定：非拉丁泄漏率沿用第一轮 PREREGISTRATION.md
第 4.1–4.4 节的**全部口径，不做任何修改**。

因此本文件**不重新实现任何判定逻辑**，而是直接 import `detect_leakage` 模块并复用
其 process_text / 五级优先规则，只替换两处与口径无关的东西：

  1. 输入目录  raw_samples → raw_samples_r2
  2. 输出文件名 findings.jsonl → findings_nonlatin_r2.jsonl（避免覆盖第一轮产物）

判定规则、文种识别、不可见字符归一化、front matter 剥离全部原样调用。

用法：
    python3 detect_leakage_r2.py
"""

import json
import os
import sys
from collections import Counter

import detect_leakage as D

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLES_DIR_R2 = os.path.join(BASE_DIR, "raw_samples_r2")


def scan_r2() -> list:
    """与 detect_leakage.scan_samples 逐行同构，只改扫描目录。"""
    records = []
    for model in sorted(os.listdir(SAMPLES_DIR_R2)):
        mdir = os.path.join(SAMPLES_DIR_R2, model)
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
            _, body = D.strip_front_matter(raw)
            body = D.normalize_invisibles(body)
            rec = D.process_text(body, model, condition, run_idx)
            rec["path"] = os.path.relpath(path, BASE_DIR)
            records.append(rec)
    return records


def wilson(k: int, n: int, z: float = 1.959963984540054):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))


def main() -> int:
    if not os.path.isdir(SAMPLES_DIR_R2):
        print(f"未找到目录：{SAMPLES_DIR_R2}")
        return 1

    # 先确认被复用的检测器本身未被改动。
    # 注意 detect_leakage.run_selftest() 返回的是「是否存在失败项」，
    # 与其 main 中的 `sys.exit(1 if run_selftest() else 0)` 一致，故此处判 True 为失败。
    if D.run_selftest():
        print("⚠ detect_leakage.py 自检未通过，中止。")
        return 1
    print()

    records = scan_r2()
    with open(os.path.join(BASE_DIR, "findings_nonlatin_r2.jsonl"), "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    n = len(records)

    # 非拉丁泄漏：与第一轮主指标同口径（自动判定为 leakage 且 kind 为 non-latin）
    nonlatin = [(r, f) for r in records for f in r["findings"]
                if f["auto_verdict"] == "leakage" and f["kind"] == "non-latin"]
    nl_samples = {(r["model"], r["condition"], r["run"]) for r, _ in nonlatin}
    amb = sum(r["n_ambiguous"] for r in records)

    lo, hi = wilson(len(nl_samples), n)

    print("=" * 78)
    print("H5'（继承指标）：第二轮非拉丁泄漏率，口径逐字沿用第一轮")
    print("=" * 78)
    print(f"样本数                      : {n}")
    print(f"非拉丁泄漏事件数            : {len(nonlatin)}")
    print(f"含非拉丁泄漏的样本数        : {len(nl_samples)}")
    print(f"样本级泄漏率                : {len(nl_samples)/n:.4f}"
          f"  (Wilson 95% CI {lo:.4f} ~ {hi:.4f})")
    print(f"自动判定为 ambiguous 的片段 : {amb}")
    print()

    print("--- 预注册决策门槛（第一轮 PREREGISTRATION.md 第 6 节）---")
    if len(nonlatin) >= 5:
        print(f"事件数 {len(nonlatin)} ≥ 5 ⇒ **结局 A**：具备跨条件推断资格")
    else:
        print(f"事件数 {len(nonlatin)} < 5 ⇒ **结局 B**：不做跨条件显著性推断，只报点估计与区间")
    print()

    if nonlatin:
        print("--- 逐条列出 ---")
        by_script = Counter(f["script"] for _, f in nonlatin)
        for scr, c in by_script.most_common():
            print(f"  文种 {scr}: {c} 起")
        print()
        for i, (r, f) in enumerate(nonlatin, 1):
            ctx = f["context"].replace("\n", " ")
            print(f"  {i}. `{f['text']}` [{f['script']}] "
                  f"{r['model']} / {r['condition']}_{r['run']}")
            print(f"     形态提示：{f['morph_hint']}")
            print(f"     上下文：{ctx}")
            print()

        print("--- 分条件 ---")
        cond_n = Counter(r["condition"] for r in records)
        cond_leak = Counter(c for (_, c, _) in nl_samples)
        for c in sorted(cond_n):
            k = cond_leak.get(c, 0)
            clo, chi = wilson(k, cond_n[c])
            print(f"  {c}: {k}/{cond_n[c]} = {k/cond_n[c]:.4f}  (CI {clo:.4f} ~ {chi:.4f})")
        print()
        print("--- 分模型 ---")
        mdl_n = Counter(r["model"] for r in records)
        mdl_leak = Counter(m for (m, _, _) in nl_samples)
        for m in sorted(mdl_n):
            k = mdl_leak.get(m, 0)
            print(f"  {m:36s}: {k}/{mdl_n[m]}")

    print()
    print("已写出：findings_nonlatin_r2.jsonl")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
