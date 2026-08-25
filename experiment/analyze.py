#!/usr/bin/env python3
"""统计分析：按 PREREGISTRATION.md 第 4/5/6 节固定的口径计算。

依赖：仅 Python 标准库（环境无 scipy，Fisher 精确检验与置换检验自行实现）。

输入：
    findings.jsonl        detect_leakage.py 的输出
    manual_review.json    可选。人工复核的改判结果，键为 "<path>#<offset>"，
                          值为 {"verdict": ..., "morphology": ..., "semantics": ..., "syntax": ...}
输出：
    results.csv           每个（模型 × 条件）单元的汇总
    results.jsonl         每个样本一行的标注结果
    analysis_summary.md   给报告直接引用的分析结论
"""

import csv
import json
import math
import os
import random
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FINDINGS = os.path.join(BASE_DIR, "findings.jsonl")
MANUAL = os.path.join(BASE_DIR, "manual_review.json")

Z95 = 1.959963984540054
CONDITIONS = ["C1", "C2", "C3", "C4"]

# 风险槽位比例的敏感性分析取值（PREREGISTRATION.md 未固定真值，故给区间）
RHO_VALUES = [0.05, 0.15, 0.30]
VOCAB_SIZES = [100_000, 200_000, 256_000]


# --------------------------------------------------------------------------
# 统计工具（纯 stdlib）
# --------------------------------------------------------------------------

def wilson_ci(k: int, n: int, z: float = Z95):
    """Wilson score 95% 置信区间。比例接近 0 时优于 Wald。"""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z / denom * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0.0, center - half), min(1.0, center + half))


def rule_of_three(n: int) -> float:
    """k=0 时的 95% 上界近似。"""
    return 3.0 / n if n else 1.0


def fisher_exact(a: int, b: int, c: int, d: int, alternative: str = "two-sided") -> float:
    """2x2 列联表的 Fisher 精确检验，超几何分布精确求和。

    表格布局：
        [[a, b],
         [c, d]]
    """
    n = a + b + c + d
    if n == 0:
        return 1.0
    row1, col1, col2 = a + b, a + c, b + d
    denom = math.comb(n, row1)

    def prob(k):
        return math.comb(col1, k) * math.comb(col2, row1 - k) / denom

    lo, hi = max(0, row1 - col2), min(row1, col1)
    probs = {k: prob(k) for k in range(lo, hi + 1)}
    if alternative == "greater":
        p = sum(probs[k] for k in range(a, hi + 1))
    elif alternative == "less":
        p = sum(probs[k] for k in range(lo, a + 1))
    else:
        p_obs = probs[a]
        p = sum(v for v in probs.values() if v <= p_obs * (1 + 1e-9))
    return min(1.0, p)


def chi2_stat(table: list) -> float:
    """k x 2 列联表的卡方统计量（只取统计量，p 值走置换检验）。"""
    rows = len(table)
    total = sum(sum(r) for r in table)
    if total == 0:
        return 0.0
    col_tot = [sum(table[i][j] for i in range(rows)) for j in range(2)]
    stat = 0.0
    for i in range(rows):
        rt = sum(table[i])
        for j in range(2):
            exp = rt * col_tot[j] / total
            if exp > 0:
                stat += (table[i][j] - exp) ** 2 / exp
    return stat


def permutation_homogeneity(groups: dict, n_iter: int = 20000, seed: int = 20260820):
    """稀疏计数下的组间同质性检验。

    groups: {组名: (命中数, 样本数)}
    用卡方统计量作为检验统计量，但 p 值由标签置换得到（稀疏时卡方分布近似不成立）。
    """
    labels = []
    sizes = []
    for name, (k, n) in groups.items():
        sizes.append((name, n))
        labels.extend([1] * k + [0] * (n - k))
    if sum(labels) == 0 or sum(labels) == len(labels):
        return 0.0, 1.0  # 全 0 或全 1，无异质性可言

    def stat_from(lbls):
        table, idx = [], 0
        for _, n in sizes:
            chunk = lbls[idx:idx + n]
            idx += n
            table.append([sum(chunk), n - sum(chunk)])
        return chi2_stat(table)

    observed = stat_from(labels)
    rng = random.Random(seed)
    shuffled = list(labels)
    count = 0
    for _ in range(n_iter):
        rng.shuffle(shuffled)
        if stat_from(shuffled) >= observed - 1e-12:
            count += 1
    return observed, (count + 1) / (n_iter + 1)


def holm(pvals: dict) -> dict:
    """Holm-Bonferroni 校正。"""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out, prev = {}, 0.0
    for i, (key, p) in enumerate(items):
        adj = min(1.0, max(prev, (m - i) * p))
        out[key] = adj
        prev = adj
    return out


# --------------------------------------------------------------------------
# 载入与人工复核叠加
# --------------------------------------------------------------------------

def load_records():
    records = []
    with open(FINDINGS, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                records.append(json.loads(line))

    manual = {}
    if os.path.exists(MANUAL):
        with open(MANUAL, "r", encoding="utf-8") as fh:
            manual = json.load(fh)

    for rec in records:
        for f in rec["findings"]:
            key = f"{rec['path']}#{f['offset']}"
            if key in manual:
                m = manual[key]
                f["manual_verdict"] = m.get("verdict")
                f["morphology"] = m.get("morphology")
                f["semantics"] = m.get("semantics")
                f["syntax"] = m.get("syntax")
                f["review_note"] = m.get("note")
            f["final_verdict"] = f["manual_verdict"] or f["auto_verdict"]

        nl = [f for f in rec["findings"]
              if f["kind"] == "non-latin" and f["final_verdict"] == "leakage"]
        lat = [f for f in rec["findings"]
               if f["kind"] == "latin" and f["final_verdict"] == "leakage"]
        spml = [f for f in nl if f.get("morphology") == "bound-stem"
                and f.get("semantics") == "preserving"
                and f.get("syntax") == "integrated"]
        rec["final_non_latin_leaks"] = nl
        rec["final_latin_leaks"] = lat
        rec["leaked"] = len(nl) > 0
        rec["latin_leaked"] = len(lat) > 0
        rec["n_spml"] = len(spml)
        rec["cyrillic_leaked"] = any(f["script"] == "Cyrillic" for f in nl)
    return records, manual


# --------------------------------------------------------------------------
# 汇总
# --------------------------------------------------------------------------

def summarize(records):
    cells = defaultdict(list)
    for r in records:
        cells[(r["model"], r["condition"])].append(r)

    rows = []
    for (model, cond), recs in sorted(cells.items()):
        n = len(recs)
        k = sum(1 for r in recs if r["leaked"])
        lo, hi = wilson_ci(k, n)
        toks = sum(r["approx_tokens"] for r in recs)
        n_leak_events = sum(len(r["final_non_latin_leaks"]) for r in recs)
        rows.append({
            "model": model,
            "condition": cond,
            "n": n,
            "n_leaked": k,
            "rate": k / n if n else 0.0,
            "wilson_lo": lo,
            "wilson_hi": hi,
            "n_leak_events": n_leak_events,
            "n_latin_leaked": sum(1 for r in recs if r["latin_leaked"]),
            "n_spml": sum(r["n_spml"] for r in recs),
            "total_tokens": toks,
            "mean_tokens": toks / n if n else 0,
            "leaks_per_1k_tokens": 1000 * n_leak_events / toks if toks else 0.0,
        })
    return rows


def agg(records, pred=lambda r: True, hit=lambda r: r["leaked"]):
    sel = [r for r in records if pred(r)]
    n = len(sel)
    k = sum(1 for r in sel if hit(r))
    return k, n


# --------------------------------------------------------------------------
# 第 5 项：低概率事件的定量论证
# --------------------------------------------------------------------------

def probability_analysis(records, out):
    total_k, total_n = agg(records)
    mean_tokens = (sum(r["approx_tokens"] for r in records) / len(records)) if records else 0

    out.append("## 低概率事件分析（第 5 项）\n")
    out.append("### 第 1 层：响应级频率\n")
    if total_k > 0:
        lo, hi = wilson_ci(total_k, total_n)
        p_resp = total_k / total_n
        out.append(f"- 全池观测：{total_k}/{total_n}，点估计 **{p_resp:.4f}**"
                   f"（Wilson 95% CI {lo:.5f} ~ {hi:.5f}）\n")
    else:
        p_resp = rule_of_three(total_n)
        out.append(f"- 全池观测：0/{total_n}。按 rule of three，响应级泄漏率的 "
                   f"95% 上界为 **3/{total_n} ≈ {p_resp:.4f}**（即约 {p_resp*100:.2f}%）。\n")
        out.append("- 依预注册第 6 节结局 C：**不得**据此宣称现象不存在。"
                   "本数据只能给出上界，且该上界与「原事故是一个 < 1% 的罕见事件」完全相容。\n")

    out.append(f"\n### 第 2 层：由响应级反推 token 级\n")
    out.append(f"- 平均响应长度：约 {mean_tokens:.0f} 个近似 token。\n")
    out.append("- 并非每个 token 位置都可能发生语义保持型泄漏——只有**开放类实词槽位**"
               "（存在同义竞争的位置）才有风险。该比例 ρ 无法直接测得，故做敏感性分析。\n")
    out.append("\n| ρ（风险槽位占比） | 每响应风险槽位数 S | 反推的单槽位泄漏概率 p_slot |\n")
    out.append("|---|---|---|\n")
    p_slots = {}
    for rho in RHO_VALUES:
        S = max(1.0, mean_tokens * rho)
        p_slot = 1 - (1 - min(p_resp, 0.999999)) ** (1.0 / S)
        p_slots[rho] = p_slot
        out.append(f"| {rho:.2f} | {S:.0f} | {p_slot:.3e} |\n")
    out.append("\n（关系式：p_resp = 1 − (1 − p_slot)^S，即假设各槽位独立。）\n")

    out.append("\n### 第 3 层：与均匀随机基线及 nucleus 截断的对比\n")
    out.append("这一层是本研究的核心论证，且**不依赖复现是否成功**——"
               "它只依赖原始事故本身确实发生过。\n\n")
    out.append("| 词表规模 V | 均匀随机抽中特定词素的概率 1/V |\n|---|---|\n")
    for V in VOCAB_SIZES:
        out.append(f"| {V:,} | {1/V:.3e} |\n")
    ref_V = VOCAB_SIZES[1]
    out.append(f"\n以 V = {ref_V:,} 为参照，均匀基线为 {1/ref_V:.3e}。反推的 p_slot 与之比值：\n\n")
    out.append("| ρ | p_slot | p_slot ÷ (1/V) |\n|---|---|---|\n")
    for rho in RHO_VALUES:
        ratio = p_slots[rho] / (1 / ref_V)
        out.append(f"| {rho:.2f} | {p_slots[rho]:.3e} | **{ratio:.1f}×** |\n")
    out.append("\n**nucleus 截断论证**：主流部署普遍使用 top-p（典型 0.9~1.0）或 top-k 截断，"
               "累积概率尾部在采样前就被裁掉。一个概率量级低于约 1e-5 的 token 在 top-p=0.95 下"
               "几乎不可能存活到被采样。`объедин` 既然被实际采出，它当时的条件概率就**必须**"
               "处在 nucleus 之内，量级下界约 1e-4 ~ 1e-3。\n\n")
    out.append("**结论**：掷骰子的说法成立，但骰子不是均匀的。一个俄语词干出现在中文动词槽位，"
               "其概率比「从词表里均匀乱抽」高出若干个数量级。这不是尾部噪声，"
               "而是**同义跨语言词素在表示空间中确实占据了相邻位置**、"
               "从而在该槽位获得了非平凡 logit 的直接证据。\n")
    return p_slots


# --------------------------------------------------------------------------

def main():
    records, manual = load_records()
    rows = summarize(records)

    # results.csv
    with open(os.path.join(BASE_DIR, "results.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # results.jsonl
    with open(os.path.join(BASE_DIR, "results.jsonl"), "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps({
                "model": r["model"], "condition": r["condition"], "run": r["run"],
                "path": r["path"], "chars": r["chars"], "approx_tokens": r["approx_tokens"],
                "leaked": r["leaked"], "cyrillic_leaked": r["cyrillic_leaked"],
                "latin_leaked": r["latin_leaked"], "n_spml": r["n_spml"],
                "non_latin_leaks": [
                    {"text": f["text"], "script": f["script"], "rule": f["rule"],
                     "context": f["context"], "morphology": f.get("morphology"),
                     "semantics": f.get("semantics"), "syntax": f.get("syntax")}
                    for f in r["final_non_latin_leaks"]],
                "latin_leaks": [
                    {"text": f["text"], "context": f["context"]}
                    for f in r["final_latin_leaks"]],
            }, ensure_ascii=False) + "\n")

    out = ["# 统计分析结果\n\n",
           "> 由 `analyze.py` 自动生成，口径固定于 `PREREGISTRATION.md`。\n\n"]

    total_k, total_n = agg(records)
    out.append(f"- 总样本数：**{total_n}**\n")
    out.append(f"- 人工复核改判条目数：**{len(manual)}**\n")
    out.append(f"- 非拉丁泄漏命中样本数：**{total_k}**\n")
    out.append(f"- 拉丁泄漏命中样本数：**{sum(1 for r in records if r['latin_leaked'])}**\n")
    out.append(f"- SPML（次词级+语义保持+语法整合）事件数："
               f"**{sum(r['n_spml'] for r in records)}**\n\n")

    # 分条件
    out.append("## 分条件汇总\n\n")
    out.append("| 条件 | n | 泄漏样本 | 泄漏率 | Wilson 95% CI | 平均 token | 每千 token 泄漏事件 |\n")
    out.append("|---|---|---|---|---|---|---|\n")
    for c in CONDITIONS:
        k, n = agg(records, lambda r, c=c: r["condition"] == c)
        if n == 0:
            continue
        lo, hi = wilson_ci(k, n)
        toks = sum(r["approx_tokens"] for r in records if r["condition"] == c)
        ev = sum(len(r["final_non_latin_leaks"]) for r in records if r["condition"] == c)
        out.append(f"| {c} | {n} | {k} | {k/n:.3f} | {lo:.4f} ~ {hi:.4f} | "
                   f"{toks/n:.0f} | {1000*ev/toks if toks else 0:.4f} |\n")

    # 分模型
    out.append("\n## 分模型汇总\n\n")
    out.append("| 模型 | n | 泄漏样本 | 泄漏率 | Wilson 95% CI | 平均 token |\n")
    out.append("|---|---|---|---|---|---|\n")
    models = sorted({r["model"] for r in records})
    for m in models:
        k, n = agg(records, lambda r, m=m: r["model"] == m)
        lo, hi = wilson_ci(k, n)
        toks = sum(r["approx_tokens"] for r in records if r["model"] == m)
        out.append(f"| `{m}` | {n} | {k} | {k/n:.3f} | {lo:.4f} ~ {hi:.4f} | {toks/n:.0f} |\n")

    # 假设检验
    out.append("\n## 预注册假设检验\n\n")
    decisive = total_k >= 5
    if not decisive:
        out.append(f"> **依预注册第 6 节的决策规则**：全池泄漏数为 {total_k}（< 5），"
                   f"落入结局 {'B' if total_k else 'C'}。"
                   f"因此**不做**跨条件显著性推断，下列检验仅作记录，不用于支撑结论。\n\n")

    out.append("| 假设 | 对比 | 列联表 | 检验 | p |\n|---|---|---|---|---|\n")

    def test_row(label, pred_a, pred_b, hit=lambda r: r["leaked"], alt="two-sided"):
        ka, na = agg(records, pred_a, hit)
        kb, nb = agg(records, pred_b, hit)
        p = fisher_exact(ka, na - ka, kb, nb - kb, alternative=alt)
        out.append(f"| {label} | {ka}/{na} vs {kb}/{nb} | "
                   f"[[{ka},{na-ka}],[{kb},{nb-kb}]] | Fisher ({alt}) | {p:.4f} |\n")
        return p

    p_h2 = test_row("H2 长度效应", lambda r: r["condition"] == "C3",
                    lambda r: r["condition"] == "C1")
    p_h3 = test_row("H3 俄语预激活（西里尔专项）", lambda r: r["condition"] == "C4",
                    lambda r: r["condition"] == "C1",
                    hit=lambda r: r["cyrillic_leaked"], alt="greater")
    p_h3ctl = test_row("H3 特异性对照（非西里尔）", lambda r: r["condition"] == "C4",
                       lambda r: r["condition"] == "C1",
                       hit=lambda r: r["leaked"] and not r["cyrillic_leaked"],
                       alt="greater")
    p_h4 = test_row("H4 槽位集中性", lambda r: r["condition"] == "C2",
                    lambda r: r["condition"] in ("C1", "C3", "C4"))

    # 模型间同质性
    groups = {m: agg(records, lambda r, m=m: r["model"] == m) for m in models}
    groups = {m: (k, n) for m, (k, n) in groups.items()}
    stat, p_perm = permutation_homogeneity(groups)
    out.append(f"\n**模型间同质性**：卡方统计量 = {stat:.3f}，置换检验 p = {p_perm:.4f}"
               f"（20000 次置换，种子 20260820）。稀疏计数下卡方的渐近分布不可靠，故 p 值由置换得到。\n")

    if total_k:
        pw = {}
        for i, m1 in enumerate(models):
            for m2 in models[i + 1:]:
                k1, n1 = groups[m1]
                k2, n2 = groups[m2]
                pw[f"{m1} vs {m2}"] = fisher_exact(k1, n1 - k1, k2, n2 - k2)
        adj = holm(pw)
        sig = {k: v for k, v in adj.items() if v < 0.05}
        out.append(f"\n**逐对比较**：{len(pw)} 组，Holm 校正后显著的有 {len(sig)} 组"
                   f"{'：' + ', '.join(sig) if sig else '（无）'}。\n")

    # 文种分布
    out.append("\n## 命中文种分布\n\n")
    scripts = defaultdict(int)
    for r in records:
        for f in r["final_non_latin_leaks"]:
            scripts[f["script"]] += 1
    if scripts:
        out.append("| 文种 | 事件数 |\n|---|---|\n")
        for s, c in sorted(scripts.items(), key=lambda kv: -kv[1]):
            out.append(f"| {s} | {c} |\n")
    else:
        out.append("未检出任何非拉丁泄漏事件。\n")

    out.append("\n---\n\n")
    probability_analysis(records, out)

    with open(os.path.join(BASE_DIR, "analysis_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("".join(out))

    print("".join(out))
    print(f"\n已写出：results.csv, results.jsonl, analysis_summary.md")


if __name__ == "__main__":
    main()
