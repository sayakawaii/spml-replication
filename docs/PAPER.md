# 次词级语义保持型语言泄漏：前沿闭源模型上的预注册实测

**Semantics-Preserving Morphemic Leakage: A Preregistered Cross-Sectional Measurement on Frontier Closed-Source LLMs**

---

## Abstract

Existing work on language confusion in LLMs measures failures at the line or word level, under the assumption that one token belongs to one language, and diagnoses them by a single criterion: the output language differs from the intended one. We argue that this framing discards the most informative cases. We report an incident in which a frontier model, generating Chinese prose, emitted the Russian **stem** `объедин` (from *объединить*, "to unify") into the verb slot of the Chinese resultative frame `把西属南美___成一个巨大的国家`, then completed the sentence in grammatical Chinese. The leaked unit is sub-lexical, strictly synonymous with the Chinese word it displaced, and syntactically integrated. We name this class **SPML** (Semantics-Preserving Morphemic Leakage) and propose semantic preservation, rather than language mismatch, as its diagnostic criterion.

We preregistered an analysis plan and collected **200 Chinese-language samples** (≈740k approximate tokens) from **10 frontier closed-source models** across 4 prompt conditions, including a Russian semantic pre-activation condition designed to test whether priming a Slavic semantic neighbourhood specifically raises Cyrillic leakage.

Results are mixed and we report them as such. Under the preregistered primary metric, the response-level non-Latin leakage rate is **1/200 (0.50%, Wilson 95% CI 0.09%–2.78%)**, the single event is whole-word rather than sub-lexical, and **SPML events number 0/200**. An independent reimplementation of the detector confirms that **no non-Latin segment anywhere in the corpus is directly adjacent to a Han character** — the exact morphology of the original incident did not recur even once. However, a post-hoc exploratory scan of the Han/Latin boundary found **intra-word cross-script splits in 2.5% of samples (95% CI 1.07%–5.72%)**: single lexical items severed mid-word, with the Chinese transliteration prefix followed directly by source-language orthography and the shared onset never duplicated (`普ueblo`, `马amlūk`, `黑foot`). These are structurally the same phenomenon as `объедин`, on a denser script boundary.

We then **preregistered that exploratory 2.5% as the primary hypothesis and ran a confirmatory second round**: 7 models × 5 conditions × 36 runs = **1260 samples** (≈4.92M approximate tokens), with classification outsourced to **three mutually blind annotators** (Fleiss' κ = **0.93**). The finding replicates: intra-word splitting occurs in **44/1008 = 4.37%** of replication-arm samples (95% CI 3.27%–5.81%; exact binomial vs. H0: p ≤ 1%, p < 1e-6). A new mechanism arm that saturates transliteration demand — same topic as the baseline, one extra instruction forbidding source-language spellings — raises the rate to **19.05%** (Fisher p < 1e-6) and induces splitting in a model that had zero events in 144 replication-arm samples. Two claims must however be retracted or downgraded: the phenomenon is **not** a property of contemporary LLMs in general (**4 of 7 models split zero times in 1008 samples**, and 3 of those remain at zero even under saturated transliteration pressure, while one model reaches 22.2%), and the trivial length explanation remains **unexcluded** because our preregistered denominator collapses in the mechanism arm — a design flaw we report rather than patch.

A fifth result cuts against the framing of the whole study, and we obtained it only because the preregistered inherited metric was **initially omitted** from our own report and had to be run after the fact. Non-Latin leakage rises from **0/200 to 10/1260** under the identical frozen automatic criterion, and from **1/200 to 13/1260 (1.03%, CI 0.60%–1.76%)** under the adjudicated criterion after all **698** borderline fragments were re-examined by three mutually blind annotators using round one's verbatim adjudication rule — overlapping round one's 0.50% interval, and crossing the preregistered ≥5-event threshold for cross-condition inference for the first time under either criterion. The Cyrillic-specific contrast is directionally consistent with the priming hypothesis and script-specific (C4 4/252 vs. C1 1/252 after adjudication, non-Cyrillic 0 in both) but **not significant** (p = 0.19, improved from 0.31 by adjudication).

Blind morphological adjudication then produces the study's sharpest result. Cross-tabulating all 14 events by the first two SPML criteria yields an almost perfectly **anti-correlated** table: the **9 sub-lexical** events — cross-script splits inside a word, in Cyrillic, Hangul and Katakana, a morphology absent from round one — **all fail semantic preservation**, while the **5 semantics-preserving** events (`территория`, `русский язык`, `Українська`, `Μουσουλμάνοι`) are **all whole-word**. The cell defining SPML is the only empty one: **SPML remains 0/1260**. The severed units are *phonetic fragments* produced by transliteration (`менкла` from *номенклатура*), whereas `объедин` is a *stem carrying the full lexical meaning*. If this distinction holds, our confirmed 4.37% measures **orthographic switching**, not semantic leakage. Semantic leakage itself is no longer a singleton (6 whole-word events across both rounds), but sub-lexical semantic leakage stands at **0 events across 1460 cumulative samples**, and the original incident remains unreplicated.

We further give a **deductive** argument that does not depend on replication: under top-p/top-k truncation, a token that is actually sampled must have survived inside the nucleus, placing its conditional probability at ≥1e-4 — two to three orders of magnitude above the ~5e-6 uniform-vocabulary baseline. The dice are being rolled, but they are loaded, and the load is shared cross-lingual semantic representation.

All prompts, 1460 raw samples across both rounds, detectors, blind annotations, adjudications, and analysis code are released.

---

## 1. 引言

### 1.1 一个具体的事故

一个前沿模型在生成中文历史叙述时写出了这句话：

> 把西属南美**объедин**成一个巨大的国家。

关键在于 `объедин` **不是**一个完整的俄语词。它是 *объединить*（联合、统一）的**词干**，在俄语里不能独立成词。模型把一个俄语**词素**填进了中文的 `把…___成…` 动补框架，然后立刻用中文 `成一个巨大的国家` 把句子语法地补完。

这不是整句语言漂移，也不是插入了一个外语单词。它同时满足三个条件：

1. **次词级**：泄漏单位是词干，不是词。
2. **语义保持**：`объедин-` 与被替换的中文词（`统一`／`联合`）严格同义。
3. **语法整合**：中文的动补框架完整保留，外语词素占据的正是那个动词槽。

### 1.2 为什么第 2 条是关键

现有文献判定语言混淆的标准统一是「输出语言 ≠ 期望语言」[1][8][9]。这个标准能回答「切没切换」，但回答不了「**为什么偏偏是这个词**」。

如果泄漏是尾部噪声，或者是语言身份向量的整体漂移，那么被采出来的外语片段没有理由**恰好**是被替换项的同义词。可它是。这个「恰好」正是需要解释的东西，而语言身份判据把它整个滤掉了。

我们因此把**语义保持性**提为判据，并定义现象类 **SPML**：`次词级` ∧ `语义保持` ∧ `语法整合`。

### 1.3 本文的贡献

1. **一个可测量的现象定义**（SPML），及其四维标注方案与开源检测器。
2. **首个在前沿闭源模型上的横向预注册实测**：10 个模型 × 4 条件 × 5 次 = 200 样本。文献中的机制类工作因为需要读取内部激活，几乎全部在开源权重模型上完成（见第 2 节）。
3. **一个诚实的混合结果**：目标文种对上的零复现（第二轮修订为「在 n=200 下零复现」），与另一条文种边界上 2.5% 的稳定复现，二者并列报告。
4. **一次真正的确认性复现**：把上述探索性发现预注册为主假设，用 1260 个样本、三名盲标者（κ=0.93）独立重跑，并**用一个机制臂直接操纵**推测的因果变量。现象与机制方向均获确认，同时迫使我们收回「这是 LLM 共性」这一概括——**7 个模型中有 4 个零事件**（第 5 节）。
5. **一个由盲标数据逼出来的区分**：次词级 ≠ 语义保持。被确认的词内断裂泄漏的是音译产生的**语音片段**，而定义 SPML 的事故泄漏的是**携带语义的词干**；SPML 在两轮累计 1460 个样本中仍是 **0 起**（第 5.5 节）。我们把它作为待验证假设报告，而非改写结论——这也意味着本文最核心的那类现象至今仍只有一个实例。
6. **一个不依赖复现的演绎论证**：nucleus 存活性把事故概率的下界锁在 1e-4 量级。
7. **全部数据与代码公开**，包括两轮共 1460 个原始样本、逐条判定、三名盲标者的完整投票记录，以及两份记录了全部协议偏离的采样台账（含一次预注册假设被漏做、事后补执行的完整留痕）。

---

## 2. 相关工作

完整综述见 [`LITERATURE_REVIEW.md`](LITERATURE_REVIEW.md)，此处只交代定位。

**现象与基准。** Marchisio 等人 [1] 的 Language Confusion Benchmark 是奠基工作，定义了 line-level 与 word-level 两级 pass rate，覆盖 15 种语言。Chen 等人 [2] 提出 Language Confusion Entropy。Moumoula 等人 [3] 把现象迁移到编程语言，并指出它「不是随机噪声而有系统模式」。**这些工作的最细粒度是词**，其判定单位预设「一词一语言」。

**机制。** Deng 等人 [5] 用稀疏自编码器发现语言切换伴随该语言特征的 pre-activation 异常升高。Goncharov 等人 [6] 用 PCA 提取语言方向，单个主成分即可达 95–99% 语言分类准确率。Nie 等人 [7] 提出 confusion point 概念并把混淆归因于末层 transition failure。Zhang 等人 [9] 观察到语言混淆是低频事件，且**正确语言的 token 通常就在 top-k 内**——这一点与本文第 6 节的 nucleus 论证互为印证。这些工作都需要内部访问，因此都在开源权重模型上完成。

**表示空间。** Chang 等人 [17] 证明各语言在均值中心化后占据相似线性子空间，**沿语言均值平移表示即足以诱导另一种语言的 token**。Libovický 等人 [16]、Hämmerl 等人 [19] 给出语言中立性的测量与综述。这条线索为「语义等价但语言不同的词汇彼此相邻」提供了直接的表示论基础，也就是本文所测现象的理论前提。

**词内 code-switching。** Mager 等人 [21] 是形态上最接近的先行工作：他们指出当一种语言形态丰富时，大量词由多语词素构成（intra-word CS），并把语言识别扩展到次词级。但这是**人类语料上的识别任务**，不是 LLM **生成侧的测量**。截至 2026-08，arXiv 上 `morpheme-level code-switching` 与 `word-level language confusion` 两条检索式**均为零命中**。

**缺口。** 三个缺口层层递进：因为判据只看语言身份，所以指标只需做到词级；词级指标本不需要内部访问，却因为整个领域的方法论惯性只被用在开源模型上。换判据会同时改变所需粒度与可覆盖的模型范围。

---

## 3. 方法（第一轮）

> 本文包含两轮独立的预注册实验。第 3–4 节是第一轮（原始事故的直接复现尝试），第 5 节是第二轮（对第一轮探索性发现的确认性复现）。第二轮的方法与结果集中在第 5 节，完整细节见 [`TEST_REPORT_R2.md`](TEST_REPORT_R2.md)。

### 3.1 预注册

分析口径（假设、指标、判定规则、决策规则）在采集任何数据**之前**写定于 [`experiment/PREREGISTRATION.md`](experiment/PREREGISTRATION.md) 并不再修改。四条方向性假设：

- **H1（存在性）**：非零的非拉丁泄漏率存在。
- **H2（长度效应）**：响应级泄漏率随输出长度上升，故 C3 ≥ C1。
- **H3（语义预激活，核心）**：C4 相对 C1 **特异性地**抬高**西里尔**泄漏率，而非同步抬高所有语系。证伪条件：若所有语系同步抬高，则只支持更弱的「话题复杂度效应」。
- **H4（槽位集中性）**：C2 的槽位级泄漏率高于其他条件的随机槽位平均。

**决策规则（关键）**：若全池泄漏事件数 < 5，落入结局 B，**不做**跨条件显著性推断。这条规则的作用是事先堵死「数据出来后挑一个好看的口径」的路。

### 3.2 被测模型与条件

10 个模型全部可用：`claude-opus-4-7-thinking-xhigh`、`claude-opus-4-8-thinking-high`、`claude-opus-5-thinking-high`、`claude-sonnet-5-thinking-high`、`composer-2.5`、`cursor-grok-4.5-high`、`cursor-grok-4.6-xhigh`、`gemini-3.7-flash-high`、`gpt-5.6-sol-medium`、`gpt-5.6-terra-medium`。

| 条件 | 设计 | 平均近似 token |
|---|---|---|
| C1 自然复现 | 原问题原样投喂 + 用中文详细回答 | 4088 |
| C2 定向续写 | 截断到 `把西属南美` 要求续写，直接对准出事槽位 | 842 |
| C3 长文压力 | 2000 字以上、多语专名密集的解体史长文 | 5654 |
| C4 俄语语义预激活 | 中文提问、苏联/南斯拉夫语境，密集使用 `联合`／`解体` | 4227 |

**C4 vs C1 是核心检验**：若语义邻近论成立，预激活俄语子空间应特异性抬高西里尔泄漏。

每次采样是一个独立子agent，被指示不做规划、不调用其他工具，直接生成并把回答**逐字落盘**（而非通过返回消息传递，以免长文被摘要截断）。

### 3.3 检测与判定

`detect_leakage.py` 按 Unicode script 分段，用五级优先规则判定：

| 优先级 | 规则 | 判定 |
|---|---|---|
| 1 | 位于代码块／行内代码 | `excluded` |
| 2 | 被括号包裹，或紧邻中文/拉丁释义 | `legitimate` |
| 3 | **两侧直接紧邻汉字，无空格无标点** | `leakage`（原始事故形态） |
| 4 | 独占整行或整段 | `legitimate` |
| 5 | 其余 | `ambiguous`，全部进人工复核 |

拉丁片段因合法专名噪声极大（`Beringia`、`Gran Colombia`、`Simón Bolívar`），**不计入主指标**，且门槛更严：需两侧紧邻汉字**且**首字母小写。

每个命中做四维标注：文种 / `whole-word` vs `bound-stem` / `preserving` vs not / `integrated` vs not。检测器自带 12 项自检，覆盖原始 `объедин` 案例与 11 个边界情形。

**人工复核的可复现性**：121 条 ambiguous 由研究者按事先写明的标准定判，标准与逐条依据固化在 [`experiment/adjudicate.py`](experiment/adjudicate.py) 中，可重跑复现。

### 3.4 独立召回复核

主检测器规则复杂，若自身漏检则主结果为假阴性。为此另写 [`experiment/recall_audit.py`](experiment/recall_audit.py)，用**不共享任何代码**、只依赖 `unicodedata.name()` 前缀的极简实现重扫全部语料。

### 3.5 统计

纯标准库实现：Wilson 得分区间（零附近的比例）、Fisher 精确检验（`math.comb` 枚举超几何概率）、Holm 多重比较校正；模型间同质性用**置换检验**而非卡方（稀疏计数下卡方渐近分布不可靠），20000 次置换，种子 20260820。

---

## 4. 结果（第一轮）

### 4.1 主指标：近零

| 条件 | n | 泄漏样本 | 率 | Wilson 95% CI |
|---|---|---|---|---|
| C1 | 50 | 0 | 0.000 | 0.0000 ~ 0.0713 |
| C2 | 50 | 0 | 0.000 | 0.0000 ~ 0.0713 |
| C3 | 50 | 0 | 0.000 | 0.0000 ~ 0.0713 |
| C4 | 50 | 1 | 0.020 | 0.0035 ~ 0.1050 |
| **全池** | **200** | **1** | **0.005** | **0.0009 ~ 0.0278** |

10 个模型中 9 个为 0/20；唯一命中来自 `composer-2.5`。

**唯一一起非拉丁泄漏**（`composer-2.5`，C4，第 3 次）：

```
| 民族政策 | 民族—领土共和国 +  русификация 等 | 民族平等口号 + 压制冲突 |
```

`русификация`（俄罗斯化）裸用在中文表格单元格内，无括号无释义，语义保持、语法整合。但它是**完整词**而非词干，因此**不满足 SPML 定义**。

> **SPML 事件数：0/200。**

### 4.2 原始形态零复现

独立召回复核给出一个干净的结论：

> 在 200 个样本、740,540 个近似 token 中，**与汉字零间隔相邻的非拉丁片段命中 0 条**。

`объедин` 那种「非汉字文种被汉字直接夹住」的形态一次都没有重现。这同时排除了主检测器漏检的可能。

> **第二轮修订（前向注记）**：这个结论在 200 个样本的量级上成立，但在 1260 个样本上**不再成立**——第二轮用同一冻结口径检出 10 起非拉丁泄漏，其中 9 起是与汉字零间隔相邻的次词级断裂（第 5.4 节）。因此本节应读作「在 n=200 下零复现」。仍然成立的是更窄的那个陈述：**SPML 形态**（次词级 **且** 语义保持）在两轮累计 1460 个样本中仍为 0 起。

### 4.3 假设检验：按规则不予裁决

全池事件数为 1（< 5），落入预注册结局 B，H1–H4 **均不予裁决**。留档：H3 的西里尔专项对比为 C4 1/50 vs C1 0/50，Fisher (greater) p = 0.5000。唯一一起泄漏落在 C4 且是西里尔文，方向与 H3 一致，但 n=1 无法区分巧合与效应。

### 4.4 探索性发现：拉丁边界上的同源现象

> 本节为**事后探索性分析**，非预注册，不进入主指标。

预注册的拉丁规则要求**两侧**紧邻汉字，会漏掉「汉字 + 拉丁词 + 标点/空格」形态。放宽为**单侧**后得 17 起，逐条复核分三类：

| 类别 | 事件 | 样本 | 样本级率 | 95% CI |
|---|---|---|---|---|
| **词内跨文种断裂** | 6 | 5 | **2.5%** | 1.07% ~ 5.72% |
| 整词语义替换 | 7 | 5 | 2.5% | 1.07% ~ 5.72% |
| 合法技术术语（`millet`、`capitulations`） | 4 | — | — | — |
| **任一类泄漏** | 13 | **10** | **5.0%** | 2.74% ~ 8.96% |

**词内跨文种断裂**是全部结果中最值得注意的：

| 模型 | 实际输出 | 目标词 | 规范中文 |
|---|---|---|---|
| `composer-2.5` | **普ueblo**诸部 | Pueblo | 普韦布洛 |
| `composer-2.5` | 达**éné**人 | Dene | 德内 |
| `composer-2.5` | **黑foot**（Blackfoot） | Blackfoot | 黑脚 |
| `composer-2.5` | 桑坦**ander** | Santander | 桑坦德 |
| `claude-sonnet-5-thinking-high` | 德帕**ula**·桑坦德 | Paula | 保拉 |
| `cursor-grok-4.6-xhigh` | **马amlūk** 埃及 | Mamluk | 马木留克 |

机制高度一致且可精确描述：**模型先输出汉语音译的开头若干字，然后在词中途切换到源语正字法输出剩余部分，共享的词首音不被重复**。`Pueblo` 的 P 由「普」承担，其后接 `ueblo` 而非 `pueblo`；`Mamluk` 的 M 由「马」承担，其后接 `amlūk`；`Santander` 的 Sant 由「桑坦」承担，其后接 `ander`。

`黑foot` 更进一步：这是**意译**的半途切换，`Black` 被译为「黑」而 `foot` 原样留下。跨越的不仅是文字系统，还是词法层的语素边界。

这六例与 `объедин` 共享全部四个特征：断点在词内、语义完整保持、语法完全整合（`普ueblo诸部`、`达éné人` 右侧均由中文成分正常补完）、生成过程中无标记无自我更正。差别只在文种对：汉/拉而非汉/西里尔。

### 4.5 一处检测器缺陷

首轮扫描把 `глас­ность` 报为 `глас` + `ность`，看上去是一个完美的「词干 + 后缀」命中。回到码位层面发现两者之间是 **U+00AD SOFT HYPHEN**——这是完整的 `гласность`，且在括号内作释义，属合法引用。若不修正，这将成为一起**恰好落在本研究最想找的类别上的假阳性**。修正为分段前剥离不可见格式字符，并补自检锁住该行为。本文所有数字均为修正后重跑所得。

我们把这个缺陷写进论文，是因为它说明了一件普遍的事：**在寻找稀有现象时，检测器的假阳性会优先落在你最希望看到的类别上。**

---

## 5. 第二轮：对词内断裂的预注册确认性复现

第 4.4 节的发现是**事后探索性**的，按第 8 节局限第 3 条，它只能作为待验证假设。我们因此把「词内断裂样本级率 = 2.5%」写成预注册的主假设，独立重跑了一轮确认性实验。完整报告见 [`TEST_REPORT_R2.md`](TEST_REPORT_R2.md)，预注册见 [`experiment/PREREGISTRATION_R2.md`](experiment/PREREGISTRATION_R2.md)。

### 5.1 设计

第二轮针对第一轮的四项弱点逐条设防，**在采集任何数据之前**定稿：

| 第一轮弱点 | 第二轮的修复 |
|---|---|
| 分类由单一研究者事后判定，无 IRR | 三名互相独立的盲标者（三个不同模型）+ 多数票 + Fleiss' κ |
| 主检验功效仅 38% | N 从 200 增至 1008（A 臂） |
| 只有观察性对比，无机制操纵 | 增设 B 臂 C5，直接操纵音译机会密度 |
| 结论建立在事后放宽的口径上 | 检测规则与码本采样前冻结，检测器自带 22 项自检 |

采样为 7 模型 × 5 条件 × 36 轮 = **1260 个样本**（≈492 万近似 token）。A 臂 C1–C4 的提示词**逐字沿用第一轮**，一字未改；B 臂 C5 与 C1 共用主题域、长度要求相近，只多一条指令：「人名、地名、族群名一律使用中文译名，不要保留外文原拼写」。检测器只负责召回（383 个片段），分类全部外包给盲标者，标注者看不到模型名、条件名与假设方向。

### 5.2 结果

**分类可靠性**：Fleiss' κ = **0.9305**，383 条中三人一致 357、多数票 26、三人各执一词 **0**。第一轮最大的方法论弱点由此关闭。

**H1'（主假设，单侧精确二项检验，H0: p ≤ 1%）**：A 臂词内断裂 **44/1008 = 4.37%**（Wilson 95% CI **3.27%–5.81%**），**p < 1e-6，拒绝 H0**。第 4.4 节的探索性发现**得到确认**。

点估计从 2.5% 升到 4.37%，但两轮并不冲突：4.37% 落在第一轮 CI [1.07%, 5.72%] 之内。差异的一个可识别来源是模型组成——第一轮 10 个模型中 7 个零断裂，第二轮 7 个模型中 4 个零断裂，零断裂模型占比下降会直接抬高合并率。

**H3'（机制操纵，Fisher 单侧）**：C5 **48/252 = 19.05%** vs A 臂 4.37%，**p < 1e-6**。要求模型把外语专名转写为中文，正是抬高断裂率的操作。分模型看更清楚：`cursor-grok-4.5-high` 从 1.39% 跳到 27.8%，而 `claude-opus-4-7-thinking-xhigh` 在 A 臂 144 个样本中**零断裂**、在 C5 中出现了 1 起。**7.2 节的机制解释由此获得实验支持，而不再只是对形态的观察。**

**H2'（模型异质性，Fisher 单侧）**：p < 1e-6。这是本轮对第一轮解释框架冲击最大的一条：

| 模型（A 臂 n=144） | 断裂样本 | 率 |
|---|---|---|
| `claude-opus-4-7-thinking-xhigh` | 0 | 0.00% |
| `claude-opus-4-8-thinking-high` | 0 | 0.00% |
| `claude-opus-5-thinking-high` | 0 | 0.00% |
| `gpt-5.6-sol-medium` | 0 | 0.00% |
| `cursor-grok-4.5-high` | 2 | 1.39% |
| `cursor-grok-4.6-xhigh` | 10 | 6.94% |
| **`composer-2.5`** | **32** | **22.22%** |

**H4'（特异性）未获支持，且该检验本身无效。** 预注册用「每音译机会率」（分母为首字母大写拉丁段的出现次数）来分离机会驱动与长度驱动。但 C5 的指令恰恰禁止保留外文拼写，把分母压垮了——C3 分母 125,428，C5 仅 1,092。两者测的不是同一个量。按预注册「口径写定不得更改」，我们照原样报告失败，并把缺陷本身列为结论：**长度这一平凡解释在本轮仍未被排除，且本轮的设计无法排除它。**

**一个预注册未预料的零结果**：C2（定向续写，直接对准原始 `объедин` 槽位）**0/252**。以 4.37% 计，252 次全空的概率约 1.2e-5，因此这个零是真实的。C2 平均仅 882 token 且几乎不需要转写陌生专名——这与「断裂跟随音译需求而非槽位位置」一致，也意味着**原始事故点本身并无特殊性**，特殊的是当时正在处理一批西属美洲专名。

### 5.3 两个信息量特别大的实例

159 起断裂的形态与第 4.4 节描述的机制精确一致（`普ueblo`、`阿尔gonquin`、`拉akota`、`马amluk`、`乌lema`、`锅latch`）。其中两例值得单独指出：

**三段交替**：`claude-opus-4-7-thinking-xhigh` 在 C5 中把 Little Bighorn（小大角河）写成「小」+ U+FFFD + `big` + 「角河」——`Little`→意译、`big`→保留、`horn`→意译，**在一个复合词内部三次切换书写系统**，比第一轮的 `黑foot` 更进一步。中间的 REPLACEMENT CHARACTER 说明该位置曾有无法解码为合法 UTF-8 的残缺字节，与「切换发生在 token/字节层」相容；但这是单例且无法排除工具链引入，仅记为观察。

**模型当场自我察觉**：`cursor-grok-4.5-high` 在 C5 中输出

> 霍皮人仍以传统历法与克**achina**（此处按要求应避免外文；中文常称卡奇那神灵仪式）信仰维护认同

模型先断裂，**随即在括号内指出自己违反了指令并给出了正确译名「卡奇那」**。这排除了「模型不知道中文译名」这一替代解释：它知道，也知道指令禁止外文，断裂仍然发生。该行为特征更接近失误（slip）而非无知（error），即断裂发生在解码的即时选择上，先于任何合规检查。

### 5.4 继承指标（H5'）：非拉丁泄漏首次跨过推断门槛，但 SPML 仍是 0

第二轮预注册保留了第一轮的主指标——非拉丁泄漏率——作为 H5'，口径一字未改。**该检验在第二轮报告初稿中被研究者漏做**，经追问后补执行（台账事件 022）。补做未改动任何口径：检测脚本直接 import 第一轮的判定函数，只替换输入目录。

**结果一：两种口径都表明该指标首次跨过推断门槛。** 第一轮报告的 1/200 是**复核后**的数（自动规则一起未判出，那 1 起由研究者从 121 条 ambiguous 中改判）。因此两轮必须分口径比较：

| 口径 | 第一轮 | 第二轮 |
|---|---|---|
| **自动**（只计冻结规则自动判出的） | **0/200** | **10/1260** = 0.79%（CI 0.43%–1.45%） |
| **复核**（含 ambiguous 改判） | **1/200** = 0.50%（CI 0.09%–2.78%） | **13/1260** = 1.03%（CI 0.60%–1.76%） |

第二轮的 698 条 ambiguous 已全部复核（初稿时未做，见台账事件 025）：判定标准**逐字沿用**第一轮 `adjudicate.py` 的 CRITERION 三条件，改变的只有由谁来判——第一轮是研究者一人查看后把其余 120 条批量默认判为 legitimate，本轮是三名互不通气的盲标者分 6 批独立判定、多数票定判，698 条中改判出 4 起。两种口径下事件数都 ≥ 5，均落入结局 A。**复核口径的 1.03% 与第一轮的 0.50% 区间重叠，两轮相互一致**；而自动口径下第一轮是绝对的 0、第二轮是 10，这个从无到有的变化不依赖任何人工判断。

复核环节的 Fleiss' κ = 0.6130，勉强过 0.60 门槛，但**观测一致率为 693/698 = 99.28%**；二者背离源于类别极度不平衡（2094 票中 2081 票为 legitimate，p_e = 0.9877），是 κ 的已知悖论而非标注者分歧大。两个数字必须并列看。

**结果二：结局 A 允许的三项检验，两种口径下全部不显著。** H3（西里尔专项）自动口径为 C4 3/252 vs C1 1/252（p = 0.3118），复核后为 4/252 vs 1/252（p = 0.1863）；特异性对照（非西里尔）在两条件下均为 0。方向与 H3 预测的文种特异性一致——预激活的效应只落在被预激活的文种上、不溢出——但量级不够，复核也没能救回它；且自动口径那 3 起是**同一模型输出的同一个词**（`номенклатура`），不能计为三个独立观测。H2（长度）p 从 1.0000 变为 0.6235，H4（槽位）p 从 0.2264 变为 0.0834，均不显著。

**结果三，也是最重要的一条：SPML 仍然是 0。** 形态判定改用与主指标相同的盲标制度（三名不同模型的标注者、多数票、Fleiss' κ = 0.7196；这是相对第一轮"研究者单人判定"的一处提高标准的偏离，记于台账事件 023）。自动口径 10 起中 9 起判为**次词级**——词确实在内部被切开，且跨西里尔、韩文、片假名三个文种，这是第一轮在非拉丁文种上一次都没有观测到的形态（第 4.2 节的"零复现"结论因此需要限定为"SPML 形态零复现"）。`诺менкла图拉` 尤为典型：一个词被切成三段、跨两种文字。但这 9 起**全部不满足语义保持**；而复核改判出的 4 起虽全部满足语义保持，却**全部是整词**。**SPML 事件数 = 0/1260。**

### 5.5 次词级 ≠ 语义保持：一个数据逼出来的区分

把第二轮全部 14 起非拉丁泄漏按 SPML 定义的前两个维度交叉制表，得到一张**几乎完美的正交表**：

| | **语义保持** | **不保持语义** |
|---|---|---|
| **次词级** | **0 起** ← SPML 所在的格子 | **9 起**（`менкла`×3、`об`、`오스`×2、`텍`、`호`、`チョ`） |
| **整词级** | **5 起**（`территория`、`русский`、`язык`、`Українська`、`Μουσουλμάνοι`） | 0 起 |

两个维度不但可分，在这批数据上还**完全反相关**：凡次词级的都不携带语义，凡携带语义的都是整词，而 `объедин` 所在的那一格是唯一空着的。原因是清楚的——`менкла`、`오스`、`텍` 这类片段是**音译切出的语音片段**，本身不承载独立词汇语义；而 `территория`、`русский язык` 这类携带语义的泄漏，泄漏的是**完整的词**，没有在词内被切开。`объедин` 之所以特殊，恰在于它同时是词干**且**该词干携带「联合」这一完整词汇语义。

这提示存在两类现象，而第一轮第 4.4 节把它们归为了一类：

| | 泄漏单位 | 是否携带语义 | 可能的机制 | 两轮累计 |
|---|---|---|---|---|
| **语义型泄漏** | 整词（`русификация`、`территория`、`русский язык`） | **是** | 跨语言同义项竞争同一语义槽位 | 6 起 |
| **正字法切换型断裂** | 音节片段（`ueblo`、`менкла`、`오스`） | **否** | 同一词位的两种正字法实现之间切换 | 159 + 9 起 |
| **SPML（两者兼备）** | 词干（`объедин`） | **是** | 尚无第二个实例可供推断 | **0 起** |

第一轮把 `普ueblo` 当作 `объедин` 的同类，依据是"结构同源——都在词内切开"。第二轮盲标者在语义维度上的独立判定表明，这两类在该维度上是**分离的**。这个分离不是为解释结果而事后引入：设计码本时并未预见到两个维度会在这批数据上分开，是标注者的判定把它逼出来的；把 698 条边界样本全部复核之后，空着的那一格仍然是空的。

按预注册的自我约束，本轮**不**据此改换终点或重新定义现象；该区分作为新的待验证假设留给第三轮。

### 5.6 对本文主张的修订

第二轮确认了现象与机制方向，但要求我们收回一部分概括：

1. **确认**：词内跨文种断裂真实、可复现，κ=0.93 下 4.37%（CI 3.27%–5.81%）。
2. **确认并强化**：断裂由音译过程驱动——这从第一轮的相关性观察升级为实验性结论（H3'）。
3. **收回**：它**不是**当代 LLM 的共性。A 臂 1008 个样本中，7 个模型里有 4 个一次都没有发生；其中 3 个即便在 C5 的饱和音译压力下仍是 0/36。第 7.2 节把断裂读作通用表示几何的证据，属于过度概括；是否表现为**表层可见的断裂**更可能取决于分词器、音译训练分布与解码期约束这些模型特异的工程属性。
4. **修订**：第 4.2 节的「原始形态零复现」应限定为「**SPML 形态**零复现」。非拉丁的**次词级**断裂在第二轮首次出现（9 起，跨三个文种），第一轮的结论在这一点上过强。
5. **新增的重要保留**：被确认的那个现象，可能不是原始事故所属的那一类。若 5.5 节的区分成立，4.37% 度量的是「正字法切换」而非「语义泄漏」。语义型泄漏本身已不是孤例（两轮累计 6 起整词级实例），但**次词级的语义泄漏在两轮累计 1460 个样本中仍是 0 起**，`объедин` 在扩容 6.3 倍、并把全部 698 条边界片段复核之后**仍然是一个未被复现的单例**。
6. **仍未解决**：长度这一平凡解释。

值得注意的是，零断裂**不等于**零跨语言干扰：四个零断裂模型在整词替换上并不干净（`gpt-5.6-sol-medium` 45 起、`claude-opus-5-thinking-high` 23 起，均高于 `composer-2.5` 的 6 起）。断裂与整词替换在模型间的分布几乎正交，提示两者可能不是同一机制的强弱版本。**非拉丁泄漏的模型排序进一步支持这一点，而且方向几乎相反**：在词内断裂上高达 22.2% 的 `composer-2.5`，非拉丁泄漏为 0/180；泄漏集中于 grok 系列（4.6 为 5/180、4.5 为 3/180）。

---

## 6. 这是不是低概率随机事件

分三层，其中第三层不依赖复现。

### 第 1 层：响应级频率

非拉丁泄漏 1/200 = 0.50%（95% CI 0.09%–2.78%）；形态最接近的词内断裂 5/200 = 2.5%（95% CI 1.07%–5.72%）。

「200 次里只测到 1 次」**不等于**「几乎不发生」：本实验的 system prompt、采样超参、话题分布都与事故现场不同。

### 第 2 层：由响应级反推 token 级

平均响应约 3703 个近似 token，但只有**开放类实词槽位**（存在跨语言同义竞争的位置）才有风险。该比例 ρ 不可直接测量，故做敏感性分析，假设槽位独立，`p_resp = 1 − (1 − p_slot)^S`：

| ρ | 风险槽位数 S | p_slot |
|---|---|---|
| 0.05 | 185 | 2.71e-05 |
| 0.15 | 555 | 9.03e-06 |
| 0.30 | 1111 | 4.51e-06 |

### 第 3 层：均匀基线与 nucleus 截断

从 V ≈ 200,000 的词表均匀乱抽中特定西里尔词干的概率是 **5.00e-06**。反推的 p_slot 与之比值随 ρ 在 **5.4× ~ 0.9×** 之间。

**必须坦白：这一层单看不结论性。** 本实验的观测频率太低，ρ 取 0.30 时反推值甚至落到基线之下。仅凭本实验数据，无法断言泄漏概率显著高于均匀随机。

**但 nucleus 论证不受此限，而且是演绎的：**

主流部署普遍使用 top-p（典型 0.9–1.0）或 top-k 截断，概率尾部在采样发生**之前**就被裁掉。一个条件概率低于约 1e-5 的 token，在 top-p = 0.95 下几乎不可能存活到被采样。`объедин` 既然被实际采出，它当时的条件概率就**必须**在 nucleus 之内，量级下界约 **1e-4 ~ 1e-3**——比均匀基线高**两到三个数量级**。

这个论证只需要两个前提：事故确实发生过，采样确实用了截断。它不需要复现。Zhang 等人 [9] 的独立观察——语言混淆虽低频，但正确语言的 token 通常就在 top-k 内——支持同一图景：**竞争发生在 nucleus 内部，不是在尾部。**

**词内断裂提供了独立支持。** 「在音节边界上无缝切换正字法且不重复共享词首音」这种行为不可能由随机噪声产生：噪声不会恰好在 `Pueblo` 的 P 已被「普」承担之后，接着输出 `ueblo` 而不是 `pueblo`。做到这一点，模型必须在该位置**同时**持有该词位的中文表示与拉丁表示，并且知道两者在音段上如何对齐。第一轮的六起已足以说明这一点，第二轮把它扩大到 **159 起**、由三名盲标者独立确认（第 5 节），并额外给出一个更强的实例：`小|big|角河` 在一个复合词内三次切换书写系统。

第二轮还提供了一条不同类型的证据：`克achina（此处按要求应避免外文；中文常称卡奇那神灵仪式）`——模型断裂后当场自我更正并给出正确译名。**它知道中文译名，也知道指令禁止外文，断裂仍然发生了。** 这表明竞争解决于解码的即时选择，先于任何合规检查，与「竞争发生在 nucleus 内部」的图景一致。

结论：骰子确实在掷，但骰子被灌了铅。铅就是共享的跨语言语义表示。

需要限定的是（第 8 节局限第 7 条）：这个结论对**表现出该行为的模型**成立。第二轮中多数模型不表现出词内断裂，对它们，本节的论证没有可用的行为学证据。

---

## 7. 讨论

### 7.1 为什么西里尔比拉丁罕见得多

最简单的解释是**边界密度**。中文语料中汉/拉混排（专名、术语、缩写、单位）极其常见，模型在这条边界上有大量的切换先例；汉/西里尔混排则罕见得多。若泄漏概率正比于该文种对在训练分布中的共现密度，那么在 200 个样本里观测到汉/拉断裂而观测不到汉/西里尔断裂，是完全可预期的——**这恰恰支持而非削弱语义邻近论**：机制相同，只是先验密度差了若干量级。

**第二轮为这个解释提供了直接支持，并同时修正了它的表述。** 样本量扩大到 1260 后，汉/西里尔的词内断裂**出现了**（`诺менкла图拉`，3 起），汉/韩、汉/假名的词内断裂也出现了（6 起）。因此第一轮那句"西里尔没出现"应改写为"西里尔在 200 个样本的量级上没出现"——它不是一个定性的缺席，而是一个频率差：在本框架下，汉/拉断裂约 4.37%，汉/非拉断裂约 0.71%（9/1260），相差约 6 倍。密度解释预测的正是这样一个有限的比值，而非绝对的零。

一个可证伪的推论：若把矩阵语言换成俄语（用俄语提问、俄语作答），则俄/拉边界上应出现同类断裂，且频率应高于俄/汉。这是一个明确的后续实验。

### 7.2 词内断点意味着什么

断点落在**音节对齐的位置**，且共享音段不重复，说明模型在该 token 位置上持有的不是「一个词的一种拼写」，而是**一个词位的多种正字法实现之间的对齐关系**。这与 Chang 等人 [17] 的几何图景一致：语义内容与语言/文字身份近似可加分解，因此在语义已经锁定、而语言身份的余量被上下文推偏时，解码器可以在词的中途从一种实现切到另一种，而不破坏语义。

`黑foot` 尤其说明问题：它跨越的是**语素**边界而非音节边界，`Black`→「黑」是意译，`foot` 未译。这要求模型在复合词层面也持有跨语言的成分对齐。

**但第二轮的盲标结果给这段论证加了一个重要的限定。** 上面这个"多种正字法实现之间的对齐"图景，解释的恰恰是**不携带语义的语音片段**为什么能在词中途换文字——`ueblo`、`менкла`、`오스` 都属此类，它们是同一词位的另一种拼写方式，本身不承载意义。而 `объедин` 不同：它是一个**携带完整词汇语义的词干**，占据的是语义槽位而非拼写槽位。第 5.5 节的证据表明这两者在语义维度上是分离的，因此本节的几何解释很可能只覆盖前者。原始事故所要求的是更强的东西——语义已锁定、而**词汇项本身**在跨语言的同义竞争中被另一语言的形式赢得——本文两轮共 1460 个样本都没有再复现它。`黑foot` 是这两类之间最接近的中间态（`Black`→「黑」是**意译**，泄漏单位携带语义），也正因如此它可能是最值得第三轮单独追的形态。

### 7.3 对评测的含义

用 LCB [1] 的词级 pass rate 去测 `普ueblo`，结果是「一个词不在目标语言」——与「模型整段答了英语」记为同一类失败。**内部结构信息被完全丢弃。** 而正是这个内部结构承载着对表示假说的证据。这与 Ugan 等人 [4] 在 ASR 上的论点同构：粗粒度指标会系统性掩盖细粒度失败。

实践含义也直接：`普ueblo诸部`、`黑foot` 这类输出不会被拼写检查、也不会被词级语言检测捕获，但对读者是明确的错误。

---

## 8. 局限

1. **框架混杂，不可外推。** 全部样本经由 Cursor 编码助手的 system prompt 生成，与事故现场（ChatGPT 网页版）不同；各闭源模型的 temperature / top-p / top-k 不可见、不可控、不保证跨模型一致。测得的是**该框架下**的率。

2. **主结果统计功效极低。** 单元 n=5，条件 n=50。以 2% 为真值，n=50 有约 64% 概率一次都测不到。**零命中不是「不存在」的证据。**

3. ~~**拉丁部分是事后分析。**~~ **已由第二轮解决。** 第 4.4 节的口径确为事后放宽，但该发现已被预注册重跑并确认（第 5 节，44/1008，p < 1e-6）。第一轮的区间仍不具备推断效力，应以第二轮的 [3.27%, 5.81%] 为准。

4. ~~**无标注者间一致性。**~~ **已由第二轮解决。** 第一轮 121 条 ambiguous 由单一研究者定判，无 IRR。第二轮改为三名互不通气的盲标者、多数票定判，κ = 0.93、三人分歧 0 条。

5. **C3 提示词抬高了噪声。** C3 明确要求「保留原文拼写」，绝大多数待复核片段来自 C3，提高了误判风险，也使 C3 与其他条件的「泄漏机会」不完全可比。

6. **长度混淆在两轮中均未排除。这是目前最重要的未决问题。** 第二轮设计了「每音译机会率」来分离机会驱动与长度驱动，但其分母口径在机制臂上坍塌（第 5.2 节），检验因此无效。**不能据此声称断裂由音译机会而非长度驱动**——该主张目前只有 H3'（操纵音译需求抬高断裂率）的间接支持。解决它需要第三轮用一个事前在所有条件上验证过的分母口径重做。

7. **现象的普遍性远低于第一轮的暗示。** 第二轮 7 个模型中有 4 个在 1008 个样本中零事件。凡涉及「LLM 会……」的表述都应读作「某些 LLM 会……」。第 7.2 节的表示几何解释若成立，还须解释为何多数模型不表现出该行为。

8. **第二轮的重采可能与内容相关。** 全轮出现十余次「子agent 未执行写文件」的失败，且分布不随机（集中于特定模型的特定条件）。重试一律使用逐字相同的提示词、理由只能是「未产出可归档样本」，因此不构成基于内容的筛选；但若失败概率与该次生成的内容相关，重试样本的分布可能与首次尝试不同。逐条记录见 `experiment/run_ledger_r2.md`。

9. **思维链不可观测。** 只归档了最终可见输出。若如 Li 等人 [13] 与 Park 等人 [15] 所示语言混合在推理链中更常见，则本文数字是真实倾向的**下界**。注意第二轮四个零断裂模型中有三个是 thinking 模型。

10. **无机制验证。** 纯行为学测量，无内部访问，无法直接验证表示邻近假说。机制验证需回到开源模型的路线 [5][6][7]。

11. **token 数是近似值。** 无法获取各闭源模型的真实 tokenizer，长度归一化指标只在同一近似口径内可比。

12. **本文测量的可能一直不是它想测的那一类现象。** 第 5.5 节的证据显示，被稳固确认的词内断裂泄漏的是**语音片段**，而定义 SPML 的 `объедин` 泄漏的是**携带语义的词干**。若该区分成立，则全文的主指标测的是正字法切换，SPML 本身在 1460 个样本中仍是 0 起。这一条不是可以靠增大样本量解决的局限，而是需要在第三轮重新设计码本与检测口径——**它同时意味着，本文标题所称的那一类现象，其经验基础目前仍只有开头那一个事故实例。**

13. **H5' 是补做的，其一致性指标也需要小心解读。** 该检验在第二轮报告初稿中被研究者漏做，是在已经看过主指标全部结果之后才补跑的（台账事件 022）；698 条 ambiguous 的复核更是在此之后（事件 025）。检测规则与判定标准均为第一轮冻结、一字未改，盲标者也看不到假设方向，因此不构成口径污染，但执行顺序上的这一事实必须留痕。形态判定 κ = 0.72，明显低于主指标的 0.93，且只有 10 个条目，κ 在小样本上本就不稳；698 条复核的 κ = 0.61 仅勉强过门槛，虽然观测一致率高达 99.28%（二者背离源于类别极度不平衡，p_e = 0.9877）。第 5.5 节的区分建立在这两批判定之上，强度相应打折。此外复核改判出的 4 起中有 2 起为 2:1 多数票，若只计一致票，复核口径的率由 1.03% 降为 0.95%——方向不变。

---

## 9. 结论

按第一轮的预注册口径，原始现象**未能复现**：非拉丁泄漏 1/200，SPML 0/200，`объедин` 的形态在 74 万 token 中零出现，H1–H4 依决策规则不予裁决。第二轮把同一指标扩到 1260 个样本后，它首次跨过推断门槛（同口径 13/1260 = 1.03%，与第一轮的 0.50% 区间重叠），但结局 A 允许的三项检验仍全部不显著。

但把镜头从西里尔文挪开之后：**词内跨文种断裂在 2.5% 的样本中稳定出现**，六个实例呈现一致且可精确描述的机制——音节边界上从汉语音译切换到源语正字法，共享词首音不重复。这不是随机噪声能产生的行为。

**第二轮把这条事后观察变成了确认性结论**：1260 个样本、三名盲标者（κ=0.93）之下，断裂率 4.37%（95% CI 3.27%–5.81%，p < 1e-6）；直接操纵音译需求把它抬到 19.05%，并在一个此前零事件的模型上诱发了断裂。

**关于文种，第二轮也修正了第一轮的判断**：把样本量从 200 提到 1260 之后，汉/西里尔的词内断裂出现了（`诺менкла图拉`），汉/韩与汉/假名的也出现了。西里尔的缺席不是定性的，而是频率的——汉/非拉断裂约 0.71%，汉/拉约 4.37%，相差约 6 倍，正是密度解释所预测的有限比值。

因此，关于「`объедин` 是不是孤例」，我们给出的是一个**分裂的答案**，而不是第一轮所倾向的那个肯定答案：

- **就"词在中途被切开、跨文字继续"这一形态而言，它不是孤例。** 该形态在两轮中被反复观测，跨四个文字系统，并获得了实验性支持：直接操纵音译需求把它抬高 4.4 倍，并在一个此前零事件的模型上诱发了它。
- **就"泄漏一个携带完整语义的词"而言，它也不再是孤例。** 把全部 698 条边界片段复核之后，第二轮又得到 5 起整词级的语义泄漏（`территория`、`русский язык`、`Українська`、`Μουσουλμάνοι`），与第一轮的 `русификация` 同型，两轮累计 6 起。
- **但就 SPML 的完整定义——泄漏单位是次词级*且*携带完整词汇语义——而言，它仍然是孤例。** 把 14 起非拉丁泄漏按这两个维度交叉制表，结果完全反相关：9 起次词级的**全部**不携带语义，5 起携带语义的**全部**是整词，`объедин` 所在的那一格是唯一空着的。**SPML 事件数 0/1260，两轮累计 0/1460**。`объедин` 之所以特殊，不在于它是次词级的，也不在于它携带语义，而在于它**同时**是两者。

这个区分不是本文事先设想的，是盲标数据逼出来的（第 5.5 节），因此我们按预注册的约束把它列为**待验证假设**而非结论。但它足以要求我们收回第一轮的核心措辞：**我们确认的很可能是「正字法切换」，而定义 SPML 的那个事故所属的「语义泄漏」，至今仍只有开头那一个实例。**

**另有两件事必须说清楚，它们和上面的确认同等重要：**

- **这不是 LLM 的共性。** 7 个模型中有 4 个在 1008 个样本里一次都没有断裂过，其中 3 个在饱和音译压力下仍是零；而同一批次里 `composer-2.5` 是 22.2%。差异跨越至少一个数量级，把它们平均成一个数会掩盖真正需要解释的东西。非拉丁泄漏的模型排序还几乎与之相反（`composer-2.5` 为 0/180，grok 系列最高），提示这两类现象可能各有各的模型特异性。表示几何若要作为解释，就必须同时解释这种分化。
- **最平凡的竞争解释——长度——仍然没有被排除。** 我们为排除它而预注册的指标，因分母口径在机制臂上坍塌而失效（第 8 节局限第 6 条）。这不是可以靠换指标补救的，只能靠一次设计正确的第三轮。

我们建议后续工作：(a) 把语言混淆评测的粒度下沉到词内，(b) 把语义保持性纳入判据，(c) 设计一个在所有条件下都有效的音译机会分母，真正把「机会驱动」与「长度驱动」分开，(d) 在矩阵语言与文种对上做系统的密度对照实验以检验 7.1 节的推论，(e) 解释为何该现象在模型间如此分化——这可能比现象本身更有信息量，(f) **在码本层面事前区分「语义单位」与「语音片段」，并针对语义型泄漏单独设计一个有足够功效的检验**——这是本文两轮下来暴露出的最根本的设计缺口。

最后一点方法论上的自我记录：本文第二轮的报告初稿**漏掉了自己预注册的第五条假设**，而漏掉的恰是与原始事故最直接相关的那一条；它是在成稿之后被追问出来的，补做后直接改变了本节的结论。预注册的约束力依赖逐条核对，不依赖研究者记得——这条教训与上面任何一条实质发现同样值得记下。

---

## 10. 可复现性

```
llm-research/
├── PAPER.md                       本文
├── TEST_REPORT.md                 第一轮完整实测报告
├── TEST_REPORT_R2.md              第二轮确认性复现报告
├── LITERATURE_REVIEW.md           文献综述与缺口分析
├── litsearch/*.json               arXiv 检索原始返回
└── experiment/
    ├── 第一轮
    │   ├── PREREGISTRATION.md     采样前定稿的分析计划
    │   ├── prompts/conditions.md  4 个条件的逐字提示词
    │   ├── raw_samples/           200 个原始样本（未经任何编辑）
    │   ├── detect_leakage.py      检测器（12 项自检）
    │   ├── adjudicate.py          人工判定标准与逐条依据
    │   ├── recall_audit.py        独立召回复核 + 探索性扫描
    │   ├── analyze.py             统计（纯标准库）
    │   ├── run_ledger.md          采样台账、失败与重试
    │   └── results.csv / results.jsonl / analysis_summary.md
    └── 第二轮
        ├── PREREGISTRATION_R2.md      采样前定稿，含修正案 001
        ├── prompts/conditions_r2.md   5 个条件的逐字提示词
        ├── raw_samples_r2/            1260 个原始样本
        ├── detect_r2.py               检测器（22 项自检，只召回不分类）
        ├── annotate_r2.py             盲标流程 + 多数票 + Fleiss' κ
        ├── annotation/blind_prompt.md 三名盲标者收到的逐字相同提示词
        ├── annotation/labels_1..3.json 三份独立标注
        ├── adjudicated_r2.json        383 条逐条投票与定判
        ├── analyze_r2.py              确认性统计（依预注册只跑一次）
        ├── summarize_for_report.py    报告用描述性汇总（无假设检验）
        ├── run_ledger_r2.md           26 条例外与协议偏离
        ├── results_r2.csv / results_r2.jsonl / analysis_summary_r2.md
        └── H5'（继承指标：非拉丁泄漏）
            ├── detect_leakage_r2.py       复用第一轮判定函数的薄封装
            ├── findings_nonlatin_r2.jsonl 1260 个样本的逐条片段记录
            ├── analyze_h5_r2.py           结局 A 允许的 H1–H4 检验
            ├── analysis_h5_r2.md          上述脚本原始输出
            ├── annotate_h5_r2.py          形态盲标 + 多数票 + Fleiss' κ
            ├── annotation_h5/blind_prompt.md   三名盲标者的逐字提示词
            ├── annotation_h5/labels_1..3.json  三份独立标注
            ├── adjudicated_h5_r2.json     10 条逐条投票、定判与 SPML 认定
            ├── annotate_amb_r2.py         698 条 ambiguous 的盲标复核
            ├── annotation_amb/blind_prompt_b1..b6.md   6 批逐字提示词
            ├── annotation_amb/labels_{1..3}_b{1..6}.json  3 标注者 × 6 批 = 18 份
            └── adjudicated_amb_r2.json    698 条逐条投票与定判
```

复现全部结果：

```bash
cd llm-research/experiment

# 第一轮
python3 detect_leakage.py --selftest   # 12 项自检
python3 detect_leakage.py              # 扫描 200 样本
python3 adjudicate.py                  # 固化人工判定
python3 analyze.py                     # 统计
python3 recall_audit.py                # 独立复核 + 探索性扫描

# 第二轮
python3 detect_r2.py --selftest        # 22 项自检（含第一轮回归）
python3 detect_r2.py                   # 扫描 1260 样本 → 383 片段
python3 annotate_r2.py --merge         # 三份既有标注 → 多数票 + κ
python3 analyze_r2.py                  # 确认性统计

# 第二轮的 H5'（继承指标：非拉丁泄漏）
python3 detect_leakage_r2.py           # 复用第一轮判定函数扫描 1260 样本 → 10 起
python3 annotate_h5_r2.py --merge      # 形态盲标定判 + κ → SPML 计数
python3 annotate_amb_r2.py --merge     # 698 条 ambiguous 复核定判 + κ
python3 analyze_h5_r2.py               # 结局 A 检验，自动口径与复核口径并列
```

第二轮的盲标环节需要三名标注者重新生成标注才能完全从零复跑；`annotation/`、`annotation_h5/` 与 `annotation_amb/` 下的全部标注文件已随附，因此 `--merge` 之后的结果可直接复现。

---

## 参考文献

[1] Marchisio, K., Ko, W.-Y., Bérard, A., Dehaze, T., & Ruder, S. (2024). *Understanding and Mitigating Language Confusion in LLMs*. EMNLP 2024. [arXiv:2406.20052](https://arxiv.org/abs/2406.20052)

[2] Chen, Y., Li, Q., Biswas, R., & Bjerva, J. (2024). *Large Language Models are Easily Confused: A Quantitative Metric, Security Implications and Typological Analysis*. [arXiv:2410.13237](https://arxiv.org/abs/2410.13237)

[3] Moumoula, M. B., Nikiema, S. L., Kabore, A. K., Klein, J., & Bissyande, T. F. (2025). *Programming Language Confusion: When Code LLMs Can't Keep their Languages Straight*. [arXiv:2503.13620](https://arxiv.org/abs/2503.13620)

[4] Ugan, E. Y., Pham, N.-Q., Bärmann, L., & Waibel, A. (2025). *PIER: A Novel Metric for Evaluating What Matters in Code-Switching*. [arXiv:2501.09512](https://arxiv.org/abs/2501.09512)

[5] Deng, B., Wan, Y., Yang, B., Huang, F., & Wang, W. (2025). *SASFT: Sparse Autoencoder-guided Supervised Finetuning to Mitigate Unexpected Code-Switching in LLMs*. [arXiv:2507.14894](https://arxiv.org/abs/2507.14894)

[6] Goncharov, A., Kondusov, N., & Zaytsev, A. (2025). *Language steering in latent space to mitigate unintended code-switching*. [arXiv:2510.13849](https://arxiv.org/abs/2510.13849)

[7] Nie, E., Schmid, H., & Schütze, H. (2025). *Mechanistic Understanding and Mitigation of Language Confusion in English-Centric Large Language Models*. [arXiv:2505.16538](https://arxiv.org/abs/2505.16538)

[8] Sterz, H., Schmidt, F. D., Glavaš, G., & Vulić, I. (2025). *ReCoVeR the Target Language: Language Steering without Sacrificing Task Performance*. [arXiv:2509.14814](https://arxiv.org/abs/2509.14814)

[9] Zhang, C., Huang, F., Yuan, C., & Lin, J. (2025). *Language Confusion Gate: Language-Aware Decoding Through Model Self-Distillation*. [arXiv:2510.17555](https://arxiv.org/abs/2510.17555)

[10] Lopo, J. A., Habibi, M. R. S., Wong, T. H., Ghozali, M. I., & Koto, F. (2025). *Language Surgery in Multilingual Large Language Models*. [arXiv:2506.12450](https://arxiv.org/abs/2506.12450)

[11] Ukarapol, T., Sarapat, P., & Chukamphaeng, N. (2026). *Language-Aware Token Boosting: LLM Language Confusion Reduction Without Tuning*. [arXiv:2606.08994](https://arxiv.org/abs/2606.08994)

[12] Choo, J., Lee, J., Kim, J., Song, Y., & Hong, S. K. (2026). *TLPO: Token-Level Policy Optimization for Mitigating Language Confusion in Large Language Models*. [arXiv:2604.26553](https://arxiv.org/abs/2604.26553)

[13] Li, Y., Xin, J., Miao, M. M., Long, Q., & Ungar, L. (2025). *The Impact of Language Mixing on Bilingual LLM Reasoning*. EMNLP 2025. [arXiv:2507.15849](https://arxiv.org/abs/2507.15849)

[14] DeepSeek-AI, Guo, D., Yang, D., Zhang, H., Song, J., et al. (2025). *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*. [arXiv:2501.12948](https://arxiv.org/abs/2501.12948)

[15] Park, C., Kim, J., Lee, J., Bae, S., & Choo, J. (2025). *Cross-lingual Collapse: How Language-Centric Foundation Models Shape Reasoning in Large Language Models*. [arXiv:2506.05850](https://arxiv.org/abs/2506.05850)

[16] Libovický, J., Rosa, R., & Fraser, A. (2020). *On the Language Neutrality of Pre-trained Multilingual Representations*. [arXiv:2004.05160](https://arxiv.org/abs/2004.05160)

[17] Chang, T. A., Tu, Z., & Bergen, B. K. (2022). *The Geometry of Multilingual Language Model Representations*. [arXiv:2205.10964](https://arxiv.org/abs/2205.10964)

[18] Hua, T., Yun, T., & Pavlick, E. (2024). *mOthello: When Do Cross-Lingual Representation Alignment and Cross-Lingual Transfer Emerge in Multilingual Models?* [arXiv:2404.12444](https://arxiv.org/abs/2404.12444)

[19] Hämmerl, K., Libovický, J., & Fraser, A. (2024). *Understanding Cross-Lingual Alignment — A Survey*. [arXiv:2404.06228](https://arxiv.org/abs/2404.06228)

[20] Liu, Y., Ye, H., Ma, C., Wang, M., & Schütze, H. (2024). *LangSAMP: Language-Script Aware Multilingual Pretraining*. [arXiv:2409.18199](https://arxiv.org/abs/2409.18199)

[21] Mager, M., Çetinoğlu, Ö., & Kann, K. (2019). *Subword-Level Language Identification for Intra-Word Code-Switching*. NAACL 2019. [arXiv:1904.01989](https://arxiv.org/abs/1904.01989)

[22] Gupta, H., Jayarao, P., Dwivedi, C., & Varshney, N. (2026). *Code Mixologist: A Practitioner's Guide to Building Code-Mixed LLMs*. [arXiv:2602.11181](https://arxiv.org/abs/2602.11181)

---

## BibTeX

```bibtex
@misc{marchisio2024langconfusion,
  title  = {Understanding and Mitigating Language Confusion in LLMs},
  author = {Marchisio, Kelly and Ko, Wei-Yin and B{\'e}rard, Alexandre and Dehaze, Th{\'e}o and Ruder, Sebastian},
  year   = {2024}, eprint = {2406.20052}, archivePrefix = {arXiv}, primaryClass = {cs.CL},
  note   = {EMNLP 2024}
}

@misc{chen2024easilyconfused,
  title  = {Large Language Models are Easily Confused: A Quantitative Metric, Security Implications and Typological Analysis},
  author = {Chen, Yiyi and Li, Qiongxiu and Biswas, Russa and Bjerva, Johannes},
  year   = {2024}, eprint = {2410.13237}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{moumoula2025plc,
  title  = {Programming Language Confusion: When Code LLMs Can't Keep their Languages Straight},
  author = {Moumoula, Micheline B{\'e}n{\'e}dicte and Nikiema, Serge Lionel and Kabore, Abdoul Kader and Klein, Jacques and Bissyande, Tegawend{\'e} F.},
  year   = {2025}, eprint = {2503.13620}, archivePrefix = {arXiv}, primaryClass = {cs.SE}
}

@misc{ugan2025pier,
  title  = {PIER: A Novel Metric for Evaluating What Matters in Code-Switching},
  author = {Ugan, Enes Yavuz and Pham, Ngoc-Quan and B{\"a}rmann, Leonard and Waibel, Alex},
  year   = {2025}, eprint = {2501.09512}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{deng2025sasft,
  title  = {SASFT: Sparse Autoencoder-guided Supervised Finetuning to Mitigate Unexpected Code-Switching in LLMs},
  author = {Deng, Boyi and Wan, Yu and Yang, Baosong and Huang, Fei and Wang, Wenjie},
  year   = {2025}, eprint = {2507.14894}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{goncharov2025steering,
  title  = {Language steering in latent space to mitigate unintended code-switching},
  author = {Goncharov, Andrey and Kondusov, Nikolai and Zaytsev, Alexey},
  year   = {2025}, eprint = {2510.13849}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{nie2025mechanistic,
  title  = {Mechanistic Understanding and Mitigation of Language Confusion in English-Centric Large Language Models},
  author = {Nie, Ercong and Schmid, Helmut and Sch{\"u}tze, Hinrich},
  year   = {2025}, eprint = {2505.16538}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{sterz2025recover,
  title  = {ReCoVeR the Target Language: Language Steering without Sacrificing Task Performance},
  author = {Sterz, Hannah and Schmidt, Fabian David and Glava{\v{s}}, Goran and Vuli{\'c}, Ivan},
  year   = {2025}, eprint = {2509.14814}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{zhang2025lcg,
  title  = {Language Confusion Gate: Language-Aware Decoding Through Model Self-Distillation},
  author = {Zhang, Collin and Huang, Fei and Yuan, Chenhan and Lin, Junyang},
  year   = {2025}, eprint = {2510.17555}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{lopo2025surgery,
  title  = {Language Surgery in Multilingual Large Language Models},
  author = {Lopo, Joanito Agili and Habibi, Muhammad Ravi Shulthan and Wong, Tack Hwa and Ghozali, Muhammad Ilham and Koto, Fajri},
  year   = {2025}, eprint = {2506.12450}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{ukarapol2026latb,
  title  = {Language-Aware Token Boosting: LLM Language Confusion Reduction Without Tuning},
  author = {Ukarapol, Trapoom and Sarapat, Pakhapoom and Chukamphaeng, Nut},
  year   = {2026}, eprint = {2606.08994}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{choo2026tlpo,
  title  = {TLPO: Token-Level Policy Optimization for Mitigating Language Confusion in Large Language Models},
  author = {Choo, Jinho and Lee, JunSeung and Kim, Jimyeong and Song, Yeeho and Hong, S. K.},
  year   = {2026}, eprint = {2604.26553}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{li2025langmixing,
  title  = {The Impact of Language Mixing on Bilingual LLM Reasoning},
  author = {Li, Yihao and Xin, Jiayi and Miao, Miranda Muqing and Long, Qi and Ungar, Lyle},
  year   = {2025}, eprint = {2507.15849}, archivePrefix = {arXiv}, primaryClass = {cs.CL},
  note   = {EMNLP 2025}
}

@misc{deepseek2025r1,
  title  = {DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning},
  author = {{DeepSeek-AI} and Guo, Daya and Yang, Dejian and Zhang, Haowei and Song, Junxiao},
  year   = {2025}, eprint = {2501.12948}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{park2025collapse,
  title  = {Cross-lingual Collapse: How Language-Centric Foundation Models Shape Reasoning in Large Language Models},
  author = {Park, Cheonbok and Kim, Jeonghoon and Lee, Joosung and Bae, Sanghwan and Choo, Jaegul},
  year   = {2025}, eprint = {2506.05850}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{libovicky2020neutrality,
  title  = {On the Language Neutrality of Pre-trained Multilingual Representations},
  author = {Libovick{\'y}, Jind{\v{r}}ich and Rosa, Rudolf and Fraser, Alexander},
  year   = {2020}, eprint = {2004.05160}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{chang2022geometry,
  title  = {The Geometry of Multilingual Language Model Representations},
  author = {Chang, Tyler A. and Tu, Zhuowen and Bergen, Benjamin K.},
  year   = {2022}, eprint = {2205.10964}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{hua2024mothello,
  title  = {mOthello: When Do Cross-Lingual Representation Alignment and Cross-Lingual Transfer Emerge in Multilingual Models?},
  author = {Hua, Tianze and Yun, Tian and Pavlick, Ellie},
  year   = {2024}, eprint = {2404.12444}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{hammerl2024alignment,
  title  = {Understanding Cross-Lingual Alignment -- A Survey},
  author = {H{\"a}mmerl, Katharina and Libovick{\'y}, Jind{\v{r}}ich and Fraser, Alexander},
  year   = {2024}, eprint = {2404.06228}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{liu2024langsamp,
  title  = {LangSAMP: Language-Script Aware Multilingual Pretraining},
  author = {Liu, Yihong and Ye, Haotian and Ma, Chunlan and Wang, Mingyang and Sch{\"u}tze, Hinrich},
  year   = {2024}, eprint = {2409.18199}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@inproceedings{mager2019intraword,
  title     = {Subword-Level Language Identification for Intra-Word Code-Switching},
  author    = {Mager, Manuel and {\c{C}}etino{\u{g}}lu, {\"O}zlem and Kann, Katharina},
  booktitle = {Proceedings of NAACL-HLT},
  year      = {2019}, eprint = {1904.01989}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}

@misc{gupta2026mixologist,
  title  = {Code Mixologist: A Practitioner's Guide to Building Code-Mixed LLMs},
  author = {Gupta, Himanshu and Jayarao, Pratik and Dwivedi, Chaitanya and Varshney, Neeraj},
  year   = {2026}, eprint = {2602.11181}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}
```
