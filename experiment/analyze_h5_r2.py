#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""H5'（继承指标）的统计分析：第二轮非拉丁泄漏。

第二轮自动判定的非拉丁泄漏事件数为 10 ≥ 5，按第一轮 PREREGISTRATION.md 第 6 节
落入**结局 A**：H1 成立，可给出率估计，并继续做 H2/H3/H4 检验与模型间比较。

本脚本执行的正是第一轮预注册第 5 节表格中规定的那几项检验，方法与 analyze.py
一致（纯标准库，Fisher 用超几何分布精确求和）。**未新增任何终点。**

两种口径并列报告，因为它们各自对应一个不同的可比对象：

  * **自动口径**：只计 detect_leakage.py 自动判为 leakage 的片段。
    与第一轮的**自动**结果（0/200）严格同口径。
  * **复核口径**：自动结果 + 698 条 ambiguous 经三名盲标者多数票改判出的 leakage。
    与第一轮的**报告值**（1/200，含研究者对 121 条 ambiguous 的复核改判）同口径。

用法：
    python3 analyze_h5_r2.py
"""

import json
import os
from collections import Counter, defaultdict
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
Z = 1.959963984540054

CYRILLIC = "Cyrillic"


def wilson(k: int, n: int):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * ((p * (1 - p) / n + Z * Z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))


def fisher(a: int, b: int, c: int, d: int, alternative: str = "greater") -> float:
    """2x2 精确检验。表为 [[a, b], [c, d]]。greater = 单尾，检验 a 偏大。"""
    n = a + b + c + d
    row1, col1 = a + b, a + c

    def p_tab(x):
        return comb(row1, x) * comb(n - row1, col1 - x) / comb(n, col1)

    lo = max(0, col1 - (n - row1))
    hi = min(row1, col1)
    if alternative == "greater":
        return sum(p_tab(x) for x in range(a, hi + 1))
    if alternative == "less":
        return sum(p_tab(x) for x in range(lo, a + 1))
    p_obs = p_tab(a)
    return sum(p_tab(x) for x in range(lo, hi + 1) if p_tab(x) <= p_obs * (1 + 1e-9))


def load_adjudicated_leaks() -> list:
    """698 条 ambiguous 中经三名盲标者多数票改判为 leakage 的条目。"""
    p = os.path.join(BASE, "adjudicated_amb_r2.json")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as fh:
        d = json.load(fh)
    return [v for v in d["items"].values() if v["verdict"] == "leakage"]


def report(recs, extra, label, note_lines, W):
    """对一种口径跑完整的结局 A 检验组。extra 为复核改判进来的事件。"""
    n_by_cond = Counter(r["condition"] for r in recs)
    n_by_model = Counter(r["model"] for r in recs)
    n_total = len(recs)

    events = [(r["model"], r["condition"], r["run"], f["text"], f["script"],
               f["morph_hint"])
              for r in recs for f in r["findings"]
              if f["auto_verdict"] == "leakage" and f["kind"] == "non-latin"]
    events += [(v["model"], v["condition"], v["run"], v["segment"], v["script"],
                "（复核改判）") for v in extra]

    samples = {(m, c, r) for m, c, r, _, _, _ in events}
    cyr = {(m, c, r) for m, c, r, _, s, _ in events if s == CYRILLIC}
    non_cyr = {(m, c, r) for m, c, r, _, s, _ in events if s != CYRILLIC}

    def cond_k(st, c):
        return sum(1 for (_, cc, _) in st if cc == c)

    W(f"## {label}")
    W()
    for l in note_lines:
        W(l)
    W()

    lo, hi = wilson(len(samples), n_total)
    W(f"- 非拉丁泄漏事件数：**{len(events)}**")
    W(f"- 含泄漏的样本数：**{len(samples)}** / {n_total}")
    W(f"- 样本级泄漏率：**{len(samples)/n_total:.4f}**"
      f"（Wilson 95% CI {lo:.4f} ~ {hi:.4f}）")
    W()

    W("### 决策门槛（第一轮 PREREGISTRATION.md 第 6 节）")
    W()
    if len(events) >= 5:
        W(f"事件数 {len(events)} ≥ 5 ⇒ **结局 A**，可做跨条件推断。")
    else:
        W(f"事件数 {len(events)} < 5 ⇒ **结局 B**，只报点估计与区间。")
    W()

    W("### 分条件（样本级）")
    W()
    W("| 条件 | n | 泄漏样本 | 率 | Wilson 95% CI | 西里尔 | 非西里尔 |")
    W("|---|---|---|---|---|---|---|")
    for c in sorted(n_by_cond):
        k = cond_k(samples, c)
        clo, chi = wilson(k, n_by_cond[c])
        W(f"| {c} | {n_by_cond[c]} | {k} | {k/n_by_cond[c]:.4f} | "
          f"{clo:.4f} ~ {chi:.4f} | {cond_k(cyr, c)} | {cond_k(non_cyr, c)} |")
    W()

    n1, n2 = n_by_cond["C1"], n_by_cond["C2"]
    n3, n4 = n_by_cond["C3"], n_by_cond["C4"]

    W("### H2（长度效应）：C3 vs C1")
    W()
    k3, k1 = cond_k(samples, "C3"), cond_k(samples, "C1")
    p2 = fisher(k3, n3 - k3, k1, n1 - k1, "two-sided")
    W(f"C3 {k3}/{n3} vs C1 {k1}/{n1}，双尾 Fisher **p = {p2:.4f}**"
      f" ⇒ {'拒绝' if p2 < 0.05 else '未能拒绝'}同质假设")
    W()

    W("### H3（俄语语义预激活，**核心**）：C4 vs C1")
    W()
    kc4, kc1 = cond_k(cyr, "C4"), cond_k(cyr, "C1")
    p_cyr = fisher(kc4, n4 - kc4, kc1, n1 - kc1, "greater")
    kn4, kn1 = cond_k(non_cyr, "C4"), cond_k(non_cyr, "C1")
    p_non = fisher(kn4, n4 - kn4, kn1, n1 - kn1, "greater")
    W(f"- **西里尔专项**：C4 {kc4}/{n4} vs C1 {kc1}/{n1}，单尾 Fisher **p = {p_cyr:.4f}**")
    W(f"- **特异性对照（非西里尔）**：C4 {kn4}/{n4} vs C1 {kn1}/{n1}，"
      f"单尾 Fisher **p = {p_non:.4f}**")
    if p_cyr < 0.05:
        W("- 判定：**拒绝 H0，H3 获支持**")
    else:
        W(f"- 判定：p = {p_cyr:.4f} 未达 α=0.05，**H3 未获统计支持**")
    W()

    W("### H4（槽位集中性）：C2 vs 其余")
    W()
    k2 = cond_k(samples, "C2")
    k_rest, n_rest = len(samples) - k2, n_total - n2
    p4 = fisher(k2, n2 - k2, k_rest, n_rest - k_rest, "two-sided")
    W(f"C2 {k2}/{n2} vs 其余 {k_rest}/{n_rest}，双尾 Fisher **p = {p4:.4f}**")
    W()

    W("### 模型间比较")
    W()
    W("| 模型 | n | 泄漏样本 | 率 |")
    W("|---|---|---|---|")
    for m in sorted(n_by_model):
        k = sum(1 for (mm, _, _) in samples if mm == m)
        W(f"| `{m}` | {n_by_model[m]} | {k} | {k/n_by_model[m]:.4f} |")
    W()

    W("### 文种分布（事件级）")
    W()
    scr = Counter(s for _, _, _, _, s, _ in events)
    W("| 文种 | 事件数 |")
    W("|---|---|")
    for s, c in scr.most_common():
        W(f"| {s} | {c} |")
    W()

    W("### 逐条清单")
    W()
    W("| # | 片段 | 文种 | 模型 | 条件 | 形态 |")
    W("|---|---|---|---|---|---|")
    for i, (m, c, r, t, s, h) in enumerate(events, 1):
        W(f"| {i} | `{t}` | {s} | `{m}` | {c}_{r} | {h} |")
    W()

    txt = Counter(t for _, _, _, t, _, _ in events)
    rep = {t: c for t, c in txt.items() if c > 1}
    if rep:
        W("**独立性警告**：以下片段重复出现，不能当作相互独立的观测——")
        for t, c in rep.items():
            owners = sorted({(m, cc) for m, cc, _, tt, _, _ in events if tt == t})
            W(f"- `{t}` 出现 {c} 次，来自 {owners}")
        W()
    W("---")
    W()


def main() -> int:
    recs = [json.loads(l) for l in
            open(os.path.join(BASE, "findings_nonlatin_r2.jsonl"), encoding="utf-8")]
    extra = load_adjudicated_leaks()
    n_amb = sum(r["n_ambiguous"] for r in recs)

    A = []

    def W(s=""):
        A.append(s)

    W("# H5'（继承指标）第二轮分析：非拉丁泄漏")
    W()
    W("> 口径逐字沿用第一轮 `PREREGISTRATION.md` 第 4.1–4.4 节"
      "（见 `PREREGISTRATION_R2.md` 4.6）。")
    W(f"> 样本数 1260；自动判为 ambiguous 的片段 {n_amb} 条，已全部经三名盲标者复核。")
    W()
    W("两种口径并列报告，因为它们各自对应一个不同的可比对象：")
    W()
    W("| 口径 | 含义 | 与第一轮的可比对象 |")
    W("|---|---|---|")
    W("| 自动 | 只计冻结规则自动判为 leakage 的片段 | 第一轮**自动**结果 **0/200** |")
    W("| 复核 | 自动结果 + ambiguous 经盲标改判出的 leakage | 第一轮**报告值** **1/200** |")
    W()
    W("---")
    W()

    report(recs, [], "口径一：自动判定（无任何人工介入）",
           ["第一轮在此口径下为 **0/200**。本轮事件全部由冻结规则自动判出，无研究者裁量。"],
           W)

    report(recs, extra, "口径二：复核后（与第一轮报告值同口径）",
           [f"在自动结果之上，追加 {n_amb} 条 ambiguous 经三名互不通气的盲标者多数票"
            f"改判出的 **{len(extra)}** 起 leakage。判定标准逐字沿用第一轮 "
            "`adjudicate.py` 的 CRITERION 三条件。",
            "",
            "第一轮在此口径下为 **1/200**（研究者对 121 条 ambiguous 复核后改判出 "
            "`русификация`）。"],
           W)

    if extra:
        W("## 复核改判出的条目")
        W()
        W("| 片段 | 文种 | 模型 | 条件 | 三人投票 | 次词级 | 语义保持 | SPML |")
        W("|---|---|---|---|---|---|---|---|")
        for v in sorted(extra, key=lambda x: (x["condition"], x["model"])):
            votes = "/".join("L" if x == "leakage" else "g" for x in v["votes"])
            W(f"| `{v['segment']}` | {v['script']} | `{v['model']}` | "
              f"{v['condition']}_{v['run']} | {votes} | "
              f"{'是' if v['sub_lexical'] else '否'} | "
              f"{'是' if v['semantic_preserving'] else '否'} | "
              f"{'**是**' if v['is_SPML'] else '否'} |")
        W()
        W("（投票列：L = leakage，g = legitimate）")
        W()
        n_spml = sum(1 for v in extra if v["is_SPML"])
        W(f"**复核新增的 SPML 事件数：{n_spml}**")
        W()

    out = "\n".join(A)
    with open(os.path.join(BASE, "analysis_h5_r2.md"), "w", encoding="utf-8") as fh:
        fh.write(out + "\n")
    print(out)
    print("\n已写出：analysis_h5_r2.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
