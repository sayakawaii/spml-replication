# Semantics-Preserving Morphemic Leakage: Data and Code

Replication materials for a two-round preregistered study of **sub-lexical
cross-script leakage** in large language model output.

The study began with a single incident: a frontier model writing Chinese prose
emitted the Russian stem `объедин` (from *объединить*, "to unify") directly into
the verb slot of the Chinese resultative frame `把西属南美___成一个巨大的国家`,
then finished the sentence in grammatical Chinese. The leaked unit was
sub-lexical, synonymous with the Chinese word it displaced, and syntactically
integrated. We named this hypothesised class **SPML** (Semantics-Preserving
Morphemic Leakage) and asked whether it reproduces.

**It does not.** Across 1460 samples we observed **zero** SPML events. What does
reproduce is a weaker neighbour: **intra-word cross-script splitting**, at
4.37% of samples in the replication arm. This repository contains everything
needed to check both claims.

## Headline results

| Quantity | Value |
| --- | --- |
| Total samples | 1460 (200 in round 1, 1260 in round 2) |
| SPML events | **0 / 1460** |
| Intra-word splitting, replication arm | 44 / 1008 = **4.37%** (Wilson 95% CI 3.27%–5.81%) |
| Exact binomial vs. H0: p ≤ 1% | p < 1e-6 |
| Mechanism arm (saturated transliteration demand) | 48 / 252 = **19.05%** (Fisher p < 1e-6) |
| Inter-annotator agreement | Fleiss' κ = **0.9305** |

### Two claims that must be qualified

These are stated up front because they limit what the data can support:

1. **The phenomenon is not general to contemporary LLMs.** Four of seven models
   split zero times in 1008 replication-arm samples, and three of those stay at
   zero even under saturated transliteration pressure. One model
   (`composer-2.5`) reaches 22.2%. Model identity dominates condition.
2. **The trivial length explanation is not excluded.** The preregistered
   per-opportunity denominator collapses in the mechanism arm, so "more tokens,
   more chances" remains live. We report this design flaw rather than patch it
   after the fact.

## Repository layout

```
experiment/          Prompts, raw samples, detectors, annotations, analysis
  PREREGISTRATION.md      Round 1 analysis plan, frozen before collection
  PREREGISTRATION_R2.md   Round 2 plan; round 1's exploratory 2.5% promoted
                          to the primary hypothesis
  prompts/                Verbatim prompt conditions for both rounds
  raw_samples/            Round 1: 10 models x 20 runs = 200 samples
  raw_samples_r2/         Round 2: 7 models x 180 runs = 1260 samples
  annotation/             Blind annotation prompt and three label sets
  annotation_amb/         Adjudication of ambiguous segments
  annotation_h5/          Supplementary H5 annotation
  detect_*.py             Detection rules, frozen per preregistration
  annotate_*.py           Blind annotation dispatch
  adjudicate.py           Majority-vote adjudication
  analyze*.py             Hypothesis tests and summary generation
  analysis_summary*.md    Generated analysis output
paper/               LaTeX sources and compiled PDF (English then Chinese)
docs/                Long-form reports and literature review
incident/            Transcript of the original 2026 incident that started this
litsearch/           Literature search records and reference verification
```

## Reproducing the analysis

The analysis code uses only the Python standard library. No GPU, no
dependencies, no model access required — the raw samples are already collected.

```bash
cd experiment
python3 detect_r2.py        # apply frozen detection rules to raw samples
python3 adjudicate.py       # majority vote over the three blind label sets
python3 analyze_r2.py       # hypothesis tests -> analysis_summary_r2.md
python3 analyze_h5_r2.py    # supplementary analysis -> analysis_h5_r2.md
```

Per the preregistration, `analyze_r2.py` was run exactly once against the
frozen plan. Re-running it reproduces `analysis_summary_r2.md` verbatim.

Sample collection itself is not re-runnable from this repository: it required
interactive access to seven commercial models in April–August 2026, and those
model versions are not pinned or archivable. This is a real limitation on
reproducibility and we would rather state it than imply otherwise.

## A caution about the annotators

The three "mutually blind annotators" are **LLMs, not humans**, and they are
drawn from the same seven models under test. Fleiss' κ = 0.93 therefore measures
LLM–LLM consistency, not human reliability, and annotator–subject independence
is not fully established. A human-validated subset is the obvious next step. The
blind annotation prompt is in `experiment/annotation/blind_prompt.md` so that
anyone can judge the scheme directly.

## What is deliberately not here

Section 11 of the paper reports four cross-script fragments observed in the
author's ordinary working sessions, outside the preregistered protocol. Those
source logs are private engineering sessions containing third-party technical
material and personal content, so they are **not released**. The paper reports
the fragments themselves and the frozen detector's verdicts on them, and states
explicitly that they enter no denominator and that model attribution could not
be established.

Everything used to compute a reported statistic is in this repository. The
Section 11 fragments are case reports, not evidence, and nothing in the results
depends on them.

## Paper

The manuscript is bilingual: English first, then the Chinese original, as
required by arXiv's non-English language policy. Build it with XeLaTeX (not
pdflatex — the paper renders Cyrillic, Greek, Han, Hangul and Katakana):

```bash
cd paper
xelatex main.tex && xelatex main.tex
```

`paper/main.pdf` is the compiled result. `paper/SUBMISSION.md` records the
submission metadata and outstanding issues.

## License

Code (`*.py`, LaTeX sources) is MIT — see [LICENSE](LICENSE).
Data (raw samples, annotations, adjudications) is CC BY 4.0 — see
[LICENSE-DATA](LICENSE-DATA).

Raw samples are verbatim model output generated from the prompts in
`experiment/prompts/`. They contain no personal data and no third-party
copyrighted text beyond ordinary factual prose about South American history.

## Citation

See [CITATION.cff](CITATION.cff).

---

## 中文说明

本仓库是一项两轮预注册研究的完整复现材料，研究对象是大语言模型输出中的**次词级跨文种泄漏**。

起因是一次事故：某前沿模型在写中文时，把俄语词干 `объедин` 直接放进了中文动补框架
`把西属南美___成一个巨大的国家` 的动词槽位，然后用合乎语法的中文把句子写完。我们把这类
现象命名为 **SPML**（语义保持的语素泄漏）并检验它能否复现。

**结论是不能复现**：1460 个样本中 SPML 事件为 **0**。真正复现的是一个较弱的近邻现象
——词内跨文种断裂，在复现臂中占样本的 **4.37%**。

两个必须限定的结论：现象**并不**是当代 LLM 的普遍属性（7 个模型中有 4 个在 1008 个样本里
一次都没断裂，而另一个达到 22.2%）；长度混淆**未被排除**（预注册的每机会分母在机制臂中失效）。

标注者是 LLM 而非人类，且与被测模型有重叠，κ = 0.93 衡量的是 LLM 之间的一致性，不等于人类信度。

论文第 11 节另报告了四例协议之外的野外片段，其源日志为含第三方技术材料与个人材料的
私人工作会话，故**不予公开**；该节明确说明这些片段不进入任何分母、且模型归属未能确立。
凡用于计算文中任何统计量的材料，都在本仓库内。
