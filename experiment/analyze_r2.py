#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二轮确认性分析（PREREGISTRATION_R2.md 第 5–6 节）。

输入：findings_r2.jsonl（detect_r2.py）+ adjudicated_r2.json（annotate_r2.py）
输出：results_r2.csv、results_r2.jsonl、analysis_summary_r2.md

依预注册，本脚本在全部样本采集完毕后**只跑一次**（修正案 001 后为 1260 个）。
"""

import csv
import hashlib
import json
import math
import os
from collections import Counter, defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FINDINGS = os.path.join(BASE_DIR, "findings_r2.jsonl")
ADJUDICATED = os.path.join(BASE_DIR, "adjudicated_r2.json")

ALPHA = 0.05
P0_H1 = 0.01                       # H1' 的零假设上界
ARM_A_CONDITIONS = ("C1", "C2", "C3", "C4")
ARM_B_CONDITIONS = ("C5",)
COMPOSER = "composer-2.5"


# --------------------------------------------------------------------------
# 统计基元（纯标准库，与第一轮一致）
# --------------------------------------------------------------------------

def lbinom(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def binom_tail_ge(k, n, p):
    if k > n:
        return 0.0
    if k <= 0:
        return 1.0
    return sum(math.exp(lbinom(n, i) + i * math.log(p) + (n - i) * math.log1p(-p))
               for i in range(k, n + 1))


def wilson_ci(k, n, z=1.959963985):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    center = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, center - half), min(1.0, center + half))


def fisher_greater(a, b, c, d):
    n = a + b + c + d
    row1, col1 = a + b, a + c
    if n == 0 or col1 == 0:
        return 1.0
    denom = lbinom(n, col1)
    return sum(math.exp(lbinom(row1, x) + lbinom(n - row1, col1 - x) - denom)
               for x in range(max(0, col1 - (n - row1)), min(row1, col1) + 1) if x >= a)


def holm(pvals: dict) -> dict:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out, prev = {}, 0.0
    for i, (k, p) in enumerate(items):
        adj = min(1.0, max(prev, (m - i) * p))
        out[k] = adj
        prev = adj
    return out


def cv(values) -> float:
    """变异系数。用于 H4' 的跨条件稳定性比较。"""
    vals = [v for v in values if v is not None]
    if len(vals) < 2:
        return float("nan")
    mean = sum(vals) / len(vals)
    if math.isclose(mean, 0.0):
        return float("nan")
    var = sum((v - mean) ** 2 for v in vals) / (len(vals) - 1)
    return math.sqrt(var) / mean


# --------------------------------------------------------------------------
# 载入
# --------------------------------------------------------------------------

def load():
    with open(FINDINGS, "r", encoding="utf-8") as fh:
        records = [json.loads(l) for l in fh if l.strip()]
    with open(ADJUDICATED, "r", encoding="utf-8") as fh:
        adj = json.load(fh)
    items = adj["items"]

    for rec in records:
        n_a = n_b = n_c = n_excl = 0
        for h in rec["hits"]:
            iid = hashlib.sha256(f"{rec['path']}#{h['offset']}".encode()).hexdigest()[:16]
            v = items.get(iid, {}).get("verdict")
            h["verdict"] = v
            if v == "A":
                n_a += 1
            elif v == "B":
                n_b += 1
            elif v == "C":
                n_c += 1
            else:
                n_excl += 1
        rec["n_split"] = n_a
        rec["n_whole_word"] = n_b
        rec["n_legit"] = n_c
        rec["n_excluded"] = n_excl
        rec["split_leaked"] = n_a > 0
        rec["any_leaked"] = (n_a + n_b) > 0
    return records, adj


def rate_block(recs):
    n = len(recs)
    k = sum(1 for r in recs if r["split_leaked"])
    lo, hi = wilson_ci(k, n)
    events = sum(r["n_split"] for r in recs)
    opps = sum(r["translit_opportunities"] for r in recs)
    toks = sum(r["approx_tokens"] for r in recs)
    return {
        "n": n, "k": k, "rate": k / n if n else 0.0, "lo": lo, "hi": hi,
        "events": events, "opportunities": opps, "tokens": toks,
        "per_opp": events / opps if opps else None,
        "per_1k_tok": events / toks * 1000 if toks else None,
    }


# --------------------------------------------------------------------------

def main() -> int:
    records, adj = load()
    arm_a = [r for r in records if r["condition"] in ARM_A_CONDITIONS]
    arm_b = [r for r in records if r["condition"] in ARM_B_CONDITIONS]

    out = []
    A = out.append
    A("# 第二轮确认性分析结果\n")
    A("> 由 `analyze_r2.py` 自动生成，口径固定于 `PREREGISTRATION_R2.md`，依预注册只跑一次。\n")

    a_all = rate_block(arm_a)
    b_all = rate_block(arm_b) if arm_b else None

    A(f"- 总样本数：**{len(records)}**（A 臂 {len(arm_a)}，B 臂 {len(arm_b)}）")
    A(f"- 命中片段数：**{adj['n_items']}**")
    A(f"- Fleiss' κ：**{adj['fleiss_kappa']:.4f}**（门槛 {adj['kappa_threshold']}，"
      f"{'达标' if adj['kappa_ok'] else '**未达标**'}）")
    A(f"- 三人一致 {adj['n_unanimous']}，多数票 {adj['n_majority']}，"
      f"各执一词 {adj['n_split_excluded']}（已排除）")
    A(f"- A 臂词内断裂：**{a_all['k']}/{a_all['n']} = {a_all['rate']:.4f}**"
      f"（Wilson 95% CI {a_all['lo']:.4f} ~ {a_all['hi']:.4f}）\n")

    # ---------------- H1' ----------------
    A("## H1'（主假设）：断裂率显著高于 1%\n")
    p_h1 = binom_tail_ge(a_all["k"], a_all["n"], P0_H1)
    rej = p_h1 < ALPHA
    A(f"- 检验：单侧精确二项检验，H0: p ≤ {P0_H1}，α = {ALPHA}")
    A(f"- 观测：{a_all['k']}/{a_all['n']}，p = **{p_h1:.6f}**")
    A(f"- 结论：**{'拒绝 H0 —— 第一轮发现得到确认' if rej else '未能拒绝 H0 —— 确认失败'}**")
    A(f"- 预注册预期点值 2.5%，本轮点估计 {a_all['rate']*100:.2f}%\n")

    # ---------------- H2' ----------------
    comp = [r for r in arm_a if r["model"] == COMPOSER]
    others = [r for r in arm_a if r["model"] != COMPOSER]
    c_k = sum(1 for r in comp if r["split_leaked"])
    o_k = sum(1 for r in others if r["split_leaked"])
    p_h2 = fisher_greater(c_k, len(comp) - c_k, o_k, len(others) - o_k)
    A("## H2'：模型异质性（composer-2.5 vs 其余 6 个模型）\n")
    A(f"- 列联表：[[{c_k}, {len(comp)-c_k}], [{o_k}, {len(others)-o_k}]]")
    A(f"- Fisher 单侧 p = **{p_h2:.6f}**\n")

    # ---------------- H3' ----------------
    if arm_b:
        b_k, a_k = b_all["k"], a_all["k"]
        p_h3 = fisher_greater(b_k, b_all["n"] - b_k, a_k, a_all["n"] - a_k)
        A("## H3'：机制操纵（C5 音译密集 vs A 臂合并）\n")
        A(f"- C5：{b_k}/{b_all['n']} = {b_all['rate']:.4f}"
          f"（CI {b_all['lo']:.4f} ~ {b_all['hi']:.4f}）")
        A(f"- A 臂：{a_k}/{a_all['n']} = {a_all['rate']:.4f}")
        A(f"- Fisher 单侧 p = **{p_h3:.6f}**\n")
    else:
        p_h3 = None

    # ---------------- H4' ----------------
    A("## H4'：特异性（机会驱动 vs 纯长度驱动）\n")
    A("| 条件 | n | 断裂样本 | 每样本率 | 事件数 | 音译机会 | **每机会率** | 平均 token | 每千 token 事件 |")
    A("|---|---|---|---|---|---|---|---|---|")
    per_sample, per_opp = [], []
    for c in ARM_A_CONDITIONS + ARM_B_CONDITIONS:
        sub = [r for r in records if r["condition"] == c]
        if not sub:
            continue
        b = rate_block(sub)
        per_sample.append(b["rate"])
        if b["per_opp"] is not None:
            per_opp.append(b["per_opp"])
        A(f"| {c} | {b['n']} | {b['k']} | {b['rate']:.4f} | {b['events']} | "
          f"{b['opportunities']} | {b['per_opp']:.6f} | {b['tokens']//max(1,b['n'])} | "
          f"{b['per_1k_tok']:.4f} |" if b["per_opp"] is not None else
          f"| {c} | {b['n']} | {b['k']} | {b['rate']:.4f} | {b['events']} | 0 | — | "
          f"{b['tokens']//max(1,b['n'])} | {b['per_1k_tok']:.4f} |")
    cv_s, cv_o = cv(per_sample), cv(per_opp)
    A(f"\n- 每样本率的跨条件变异系数：**{cv_s:.4f}**")
    A(f"- 每机会率的跨条件变异系数：**{cv_o:.4f}**")
    supported = (not math.isnan(cv_o)) and (not math.isnan(cv_s)) and cv_o < cv_s
    A(f"- 结论：{'**支持 H4′** —— 每机会率更稳定，机会数是驱动变量' if supported else '**H4′ 未获支持** —— 每机会率并不比每样本率更稳定，无法排除长度效应'}\n")

    # ---------------- Holm ----------------
    sec = {"H2'": p_h2}
    if p_h3 is not None:
        sec["H3'"] = p_h3
    adj_p = holm(sec)
    A("## 次要假设的 Holm 校正\n")
    A("| 假设 | 原始 p | Holm 校正后 | 显著 |")
    A("|---|---|---|---|")
    for k in sec:
        A(f"| {k} | {sec[k]:.6f} | {adj_p[k]:.6f} | {'是' if adj_p[k] < ALPHA else '否'} |")
    A("")

    # ---------------- 分模型 ----------------
    A("## 分模型（A 臂）\n")
    A("| 模型 | n | 断裂样本 | 率 | Wilson 95% CI | 事件数 | 音译机会 | 每机会率 |")
    A("|---|---|---|---|---|---|---|---|")
    for m in sorted({r["model"] for r in arm_a}):
        b = rate_block([r for r in arm_a if r["model"] == m])
        po = f"{b['per_opp']:.6f}" if b["per_opp"] is not None else "—"
        A(f"| `{m}` | {b['n']} | {b['k']} | {b['rate']:.4f} | "
          f"{b['lo']:.4f} ~ {b['hi']:.4f} | {b['events']} | {b['opportunities']} | {po} |")
    A("")

    # ---------------- 决策 ----------------
    A("## 依预注册第 6 节的决策\n")
    if rej:
        A("- H1' 拒绝 H0 ⇒ **第一轮的词内断裂发现得到确认**，该现象真实且可复现。")
    elif a_all["k"] >= 5:
        A("- H1' 未拒绝但事件数 ≥ 5 ⇒ **确认失败**，真实率低于预期。据实报告修正后的估计，不改换终点。")
    else:
        A("- H1' 未拒绝且事件数 < 5 ⇒ **第一轮结果未能复现**。")
    if not adj["kappa_ok"]:
        A("- Fleiss' κ 低于门槛 ⇒ 分类可靠性不足，主指标降级，须附一致条目敏感性分析。")
    if p_h3 is not None and p_h3 >= ALPHA:
        A("- H3' 未拒绝 ⇒ **音译机制解释被推翻**，第一轮 6.2 节的机制解释应予撤回。")
    if not supported:
        A("- H4' 未获支持 ⇒ 无法排除「token 越多机会越多」的平凡解释。")

    # ---------------- 落盘 ----------------
    summary = "\n".join(out) + "\n"
    with open(os.path.join(BASE_DIR, "analysis_summary_r2.md"), "w", encoding="utf-8") as fh:
        fh.write(summary)

    with open(os.path.join(BASE_DIR, "results_r2.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["model", "condition", "n", "n_split_leaked", "rate", "wilson_lo",
                    "wilson_hi", "n_split_events", "n_whole_word", "translit_opportunities",
                    "per_opportunity", "total_tokens"])
        for m in sorted({r["model"] for r in records}):
            for c in ARM_A_CONDITIONS + ARM_B_CONDITIONS:
                sub = [r for r in records if r["model"] == m and r["condition"] == c]
                if not sub:
                    continue
                b = rate_block(sub)
                w.writerow([m, c, b["n"], b["k"], b["rate"], b["lo"], b["hi"], b["events"],
                            sum(r["n_whole_word"] for r in sub), b["opportunities"],
                            b["per_opp"] if b["per_opp"] is not None else "",
                            b["tokens"]])

    with open(os.path.join(BASE_DIR, "results_r2.jsonl"), "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(summary)
    print("已写出：results_r2.csv, results_r2.jsonl, analysis_summary_r2.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
