#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二轮样本量的功效计算（PREREGISTRATION_R2.md 第 7 节）。

在采样之前跑，用于确定 r（每模型每条件的轮数）。三个终点对样本量的要求差一个
数量级，样本量由其中最贵的那个决定：

  终点 1  合并率的精度，以及「率显著高于 1%」的检验功效  ← 瓶颈
  终点 2  模型异质性（composer-2.5 vs 其余 9 个模型）
  终点 3  存在性（观测到 ≥1 起）——在任何 r 下都已饱和，不构成约束

用法：python3 power_analysis.py
"""

import math
import random

# 第一轮探索性点估计
P_TRUE = 0.025
# 第一轮观测到的分模型率：composer-2.5 3/20，其余 9 模型合计 2/180
P_COMPOSER = 0.15
P_OTHERS = 0.011

ALPHA = 0.05
N_MODELS = 10
N_COND_ARM_A = 4
SEED = 20260821


def lbinom(n: int, k: int) -> float:
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def binom_tail_ge(k: int, n: int, p: float) -> float:
    """P(X >= k)，X ~ Binomial(n, p)。用对数空间避免大 n 溢出。"""
    if k > n:
        return 0.0
    if k <= 0:
        return 1.0
    return sum(math.exp(lbinom(n, i) + i * math.log(p) + (n - i) * math.log1p(-p))
               for i in range(k, n + 1))


def critical_k(n: int, p0: float, alpha: float = ALPHA) -> int:
    """单侧二项检验 H0: p <= p0 的拒绝域下界。"""
    for k in range(n + 2):
        if binom_tail_ge(k, n, p0) <= alpha:
            return k
    return n + 1


def wilson_ci(k: int, n: int, z: float = 1.959963985) -> tuple:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    center = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, center - half), min(1.0, center + half))


def fisher_greater(a: int, b: int, c: int, d: int) -> float:
    """2x2 表的单侧 Fisher 精确检验（右尾）。"""
    n = a + b + c + d
    row1, col1 = a + b, a + c
    denom = lbinom(n, col1)
    total = 0.0
    for x in range(max(0, col1 - (n - row1)), min(row1, col1) + 1):
        if x >= a:
            total += math.exp(lbinom(row1, x) + lbinom(n - row1, col1 - x) - denom)
    return total


def power_heterogeneity(r: int, trials: int = 4000) -> float:
    """模型异质性检验的功效，由蒙特卡洛给出（Fisher 的精确功效无闭式）。"""
    n_c = N_COND_ARM_A * r
    n_o = (N_MODELS - 1) * N_COND_ARM_A * r
    hits = 0
    for _ in range(trials):
        a = sum(random.random() < P_COMPOSER for _ in range(n_c))
        c = sum(random.random() < P_OTHERS for _ in range(n_o))
        if fisher_greater(a, n_c - a, c, n_o - c) < ALPHA:
            hits += 1
    return hits / trials


def main() -> int:
    random.seed(SEED)
    runs = (5, 10, 15, 20, 25, 30, 40)

    print("=" * 104)
    print("终点 1｜合并率精度与「率 > 1%」的功效        A 臂 N = 10 模型 × 4 条件 × r")
    print("=" * 104)
    print(f"{'r':>3} {'N':>5} | {'Wilson 95% CI (p̂=2.5%)':^24} | {'宽度':>7} | "
          f"{'功效 p>1%':>9} | {'功效 p>1.5%':>11}")
    print("-" * 104)
    for r in runs:
        n = N_MODELS * N_COND_ARM_A * r
        k = round(P_TRUE * n)
        lo, hi = wilson_ci(k, n)
        pw10 = binom_tail_ge(critical_k(n, 0.010), n, P_TRUE)
        pw15 = binom_tail_ge(critical_k(n, 0.015), n, P_TRUE)
        mark = "  ← 选定" if r == 20 else ""
        print(f"{r:>3} {n:>5} | [{lo*100:5.2f}%, {hi*100:5.2f}%] (k={k:>3}) | "
              f"{(hi-lo)*100:5.2f}pp | {pw10*100:8.1f}% | {pw15*100:10.1f}%{mark}")

    print()
    print("=" * 104)
    print(f"终点 2｜模型异质性：composer-2.5 ({P_COMPOSER:.0%}) vs 其余 9 模型 "
          f"({P_OTHERS:.1%})，Fisher 单侧 α={ALPHA}")
    print("=" * 104)
    print(f"{'r':>3} | {'n(composer)':>12} {'n(其余)':>9} | {'期望命中':>17} | {'功效':>7}")
    print("-" * 104)
    for r in runs:
        n_c = N_COND_ARM_A * r
        n_o = (N_MODELS - 1) * N_COND_ARM_A * r
        pw = power_heterogeneity(r)
        mark = "  ← 选定" if r == 20 else ""
        print(f"{r:>3} | {n_c:>12} {n_o:>9} | {n_c*P_COMPOSER:6.1f} vs {n_o*P_OTHERS:6.1f} | "
              f"{pw*100:6.1f}%{mark}")

    print()
    print("=" * 104)
    print("成本估算（依第一轮实测：200 样本 ≈ 740k 输出 token，平均 3703 token/样本）")
    print("=" * 104)
    for r in runs:
        n_a = N_MODELS * N_COND_ARM_A * r
        n_b = N_MODELS * r
        tot = n_a + n_b
        mark = "  ← 选定" if r == 20 else ""
        print(f"  r={r:>2}  A臂 {n_a:>5} + B臂 {n_b:>4} = {tot:>5} 样本  "
              f"≈ {tot*3703/1000:>7.0f}k token  相对第一轮 {tot/200:>4.1f}×{mark}")

    print()
    print("结论：瓶颈是终点 1。r=20 给出主检验 93.6% 功效、异质性 99.9%，")
    print("      CI 宽度 2.21pp（第一轮 4.65pp）。再往上边际收益显著递减。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
