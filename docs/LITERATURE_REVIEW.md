# 文献综述：从 language confusion 到次词级语义保持型语言泄漏

> 检索日期 2026-08-20。全部检索通过 arXiv API 执行，原始返回归档在 [`litsearch/`](litsearch/)，可复现。

---

## 1. 检索方法

用 arXiv API（`http://export.arxiv.org/api/query`）执行 20 组检索式，覆盖三个方向：现象与基准、机制与缓解、表示空间理论。逐条返回已存为 JSON。

**现象与缓解方向：**

| 检索式 | 命中 |
|---|---|
| `all:"language confusion" AND all:"large language models"` | 16 |
| `abs:"code-switching" AND abs:"language model"` | 25 |
| `all:"unintended code-switching"` | 1 |
| `all:"language consistency reward"` | 3 |
| `all:"script mixing" AND all:"generation"` | 1 |

**粒度与缺口确认方向（关键）：**

| 检索式 | 命中 | 说明 |
|---|---|---|
| **`all:"morpheme-level" AND all:"code-switching"`** | **0** | 全库零命中 |
| **`all:"word-level" AND all:"language confusion"`** | **0** | 全库零命中 |
| `all:"intra-word" AND all:"code-switching"` | 3 | 全部是识别/评测任务，非 LLM 生成 |
| `all:"language leakage"` | 1 | 唯一命中是计算机视觉论文，与本主题无关 |
| `all:"sub-lexical" AND all:"language"` | 7 | 均为手写识别、音系学等，与 LLM 生成无关 |
| `abs:"morphological" AND abs:"code-switching" AND abs:"generation"` | 4 | 均为 ASR / 区域性基准，非本现象 |

**表示空间理论方向：**

| 检索式 | 命中 |
|---|---|
| `abs:"language-neutral" AND abs:"representation" AND abs:"multilingual"` | 12 |
| `abs:"language-specific neurons" AND abs:"multilingual"` | 20 |
| `abs:"subword" AND abs:"cross-lingual" AND abs:"transfer"` | 25 |

**「morpheme-level code-switching」与「word-level language confusion」两条检索式在 arXiv 全库均为零命中**，是本研究缺口论证的直接依据。

---

## 2. 研究现状

### 2.1 现象界定与基准：粒度停在行 / 词

Marchisio 等人 [1] 提出 **Language Confusion Benchmark (LCB)**，是这个领域的奠基工作。他们覆盖 15 种类型学上有差异的语言，定义了两级指标：**line-level pass rate**（整行是否在目标语言）与 **word-level pass rate**（是否有词来自其他语言）。结论是 Llama Instruct 与 Mistral 的语言混淆率很高，即便最强的模型也无法稳定地用用户要求的语言作答；英语中心的 base 模型更容易混淆，few-shot 会加剧问题。

这里有一个至今未被突破的边界：**LCB 的最细粒度是「词」**。它的判定单位假设「一个词属于一种语言」——这正是本研究要挑战的假设。

Chen 等人 [2] 提出 **Language Confusion Entropy**，用语言类型学与词汇变异构造语言分布来量化混淆程度，并讨论了安全含义。粒度同样在词及以上。

Moumoula 等人 [3] 把这个现象迁移到代码领域，定义 **Programming Language Confusion (PLC)**，评测 10 个模型、6 个多语数据集，发现 PLC 普遍存在且**不是随机噪声，而是有系统模式**——「不是随机噪声」这个判断与本研究第 4 节的论证同构，只是发生在编程语言而非自然语言上。

Ugan 等人 [4] 在 ASR 评测中指出通用指标（WER）会掩盖 code-switching 上的真实性能，提出只关注特定词的 **PIER** 指标。这提示了一个方法论要点：**粗粒度指标会系统性地掩盖细粒度失败**，本研究观测到的次词级现象若用 LCB 的词级 pass rate 去测，会被整体归为「一个词错了」而丢掉全部结构信息。

### 2.2 机制解释：从 SAE 到语言方向

Deng 等人 [5] 用**稀疏自编码器（SAE）**分析非预期 code-switching，发现当模型切换到某语言时，**该语言的特征呈现异常升高的 pre-activation 值**，并据此提出 SASFT 缓解方法。这是目前对本现象最直接的机制证据：语言身份是表示空间中一个可分离、可被过度激活的方向。

Goncharov 等人 [6] 用 **PCA 在平行翻译上提取语言方向**，沿该轴推移 token 嵌入即可控制语言身份；**单个主成分就能达到 95–99% 的语言分类准确率**。这意味着语言身份在末层近乎线性可分，而语义则大体正交于它——这正是「语义等价但语言不同的词汇彼此相邻」的表示论基础。

Nie 等人 [7] 做了第一个语言混淆的**机制可解释性**研究，提出 **confusion point (CP)** 概念——语言切换发生的具体位置，并通过 TunedLens 逐层分析与神经元归因，把混淆归因于**末层的 transition failure**，且编辑少量关键神经元即可缓解。`объедин` 事故正是一个教科书式的 CP，只不过它发生在词的**内部**，而 CP 文献默认 CP 落在词边界上。

Sterz 等人 [8] 的 **ReCoVeR** 与 Zhang 等人 [9] 的 **Language Confusion Gate (LCG)** 代表两条缓解路线：前者用语言特定的 steering vector，后者在解码期做 token 过滤。LCG 的两个观察对本研究很重要：**语言混淆是低频事件**，且**正确语言的 token 通常就在 top-k 内**——后者与本研究第 4 节的 nucleus 论证互为印证：竞争发生在 nucleus 内部，而不是尾部。

Lopo 等人 [10] 的 **Language Surgery / ITLC** 证实中间层存在自然涌现的表示对齐，可以在**不损害语义**的前提下做语言特定的操控。Ukarapol 等人 [11] 与 Choo 等人 [12] 分别给出免微调的 token boosting 与 token 级策略优化（TLPO），后者明确指出序列级方法（DPO/ORPO/GRPO）粒度太粗会损害通用能力，**需要更细粒度的干预**——这条趋势与本研究「需要更细粒度的测量」是同一枚硬币的两面。

### 2.3 推理链中的语言混合：不只是缺陷

Li 等人 [13] 研究中英双语推理模型的语言切换，把 **RLVR** 认定为导致语言混合的关键训练阶段，并给出一个反直觉的结论：**语言混合可以提升推理表现**，强行禁止反而掉点。DeepSeek-R1 [14] 也报告了同样的张力——引入 language consistency reward 会让模型可读性变好但**性能略有下降**。

Park 等人 [15] 提出 **Cross-lingual Collapse**：RLVR 训练下，多语模型的思维链会退回其主导预训练语言（通常是英语），即便提示是另一种语言。

这条线索对本研究有一个直接的方法论后果：**本实验只能观测最终可见输出，观测不到思维链**。如果语言混合在推理链中更常见，那么本研究测得的率是真实倾向的下界（已写入 `TEST_REPORT.md` 局限第 7 条）。

### 2.4 表示空间：为什么跨语言同义项会相邻

这一支是本现象的理论基础。Libovický 等人 [16] 直接测量多语上下文嵌入的语言中立性，发现默认情况下只是**中等程度**中立，但**减去语言均值**（centering）即可显著提高中立性。Chang 等人 [17] 进一步刻画几何结构：**各语言在均值中心化后占据相似的线性子空间**，子空间均值沿「语言敏感轴」分开，而另有一批稳定的「语言中立轴」编码位置与词性等信息；**只要把表示沿语言均值平移，就足以诱导模型产出另一种语言的 token**。

这条结果几乎是本现象的充分解释：如果「语义」与「语言身份」在表示上近似可加分解，那么在一个语义已经确定、而语言身份的余量恰好被上下文推偏的位置上，解码出一个**同义的外语形式**就是完全自然的结果。

Hua 等人 [18] 用合成任务 mOthello 指出，朴素多语预训练**并不**自动学到语言中立表示，而 **anchor token**（跨语言同形的词项）有助于对齐。Hämmerl 等人 [19] 的综述总结了跨语言对齐的方法谱系，并论证**语言中立与语言特定信息之间的权衡才是关键**。Liu 等人 [20] 的 LangSAMP 显式引入**语言与文字系统（script）嵌入**——文字系统被单独建模这一点，与本研究观测到的「汉/拉边界远比汉/西里尔边界稀疏」相呼应。

### 2.5 语言学侧：词内 code-switching 早有定义

Mager 等人 [21] 是与本现象**形态上最接近**的先行工作。他们指出传统 code-switching 语言识别都假设「一个 token 一种语言」，但**当其中一种语言形态丰富时，大量词由来自多种语言的词素构成**，即 **intra-word CS**；他们把语言识别任务扩展到次词级（切分混合词并给每一段打语言标签），在西班牙语–Wixarika 与德语–土耳其语数据集上验证。

这篇的意义是双重的：

- **它证明本研究观测到的形态在语言学上是真实存在且已被命名的类别**（intra-word code-switching / 词内语码转换），本研究不是在描述一个 artifact。
- **它同时界定了缺口**：这项工作是在**人类语料**上做**识别**，不是在 LLM **生成**中做**测量**。到 2026-08 为止，arXiv 上没有把 intra-word CS 作为 LLM 生成失败模式来测量的工作（`morpheme-level code-switching` 零命中即为佐证）。

Gupta 等人 [22] 的实践指南综述给出了 CSW 研究在数据、建模、评测三个维度的统一分类法，可作为定位坐标；其中评测部分同样未涉及次词级的生成侧测量。

---

## 3. 缺口分析

综合上述检索，本研究要填的是三个正交的缺口。

### 缺口 A：粒度——文献最细到「词」，没有到「词素」

- LCB [1] 的两级指标是 line-level 与 word-level，判定单位预设「一词一语言」。
- `morpheme-level code-switching` 与 `word-level language confusion` 在 arXiv 全库**零命中**。
- 唯一处理词内 CS 的工作 [21] 是**人类语料上的识别任务**，不是 LLM 生成侧的测量。
- 后果：像 `объедин`（俄语词干嵌入中文动补框架）或 `普ueblo`（汉语音译首字 + 拉丁词尾）这样的事件，在现有指标下会被计为「一个词错了」，其**内部结构信息被完全丢弃**。而恰恰是这个内部结构——断点在词内、共享音段不重复——构成了对共享语义表示最有力的证据。

### 缺口 B：模型覆盖——机制研究必须开源，横向实测却缺席

- 机制类工作 [5][6][7][10] 需要读取内部激活，因此几乎全部在开源权重模型（Qwen、Llama、Mistral）上完成，这是方法上的必然。
- 缓解类工作 [8][9][11][12] 同理，需要改解码或改权重。
- 结果是：**没有工作在前沿闭源模型上做横向的行为学实测**。而闭源模型恰恰是绝大多数真实用户实际接触的对象，原始事故也发生在闭源模型上。
- 本研究做的是纯行为学测量（只看输出、不需内部访问），因此可以覆盖 10 个当代前沿模型（Claude / GPT / Gemini / Grok / Composer 系列），补上这块空白。

### 缺口 C：判据——「语言不对」vs「语义保持」

- 现有工作的判据统一是**「输出语言 ≠ 期望语言」**：LCB [1] 看 pass rate，LCG [9] 看 token 的语言家族，ReCoVeR [8] 看语言分类准确率。
- 这个判据回答「切没切换」，但**回答不了「为什么是这个词」**。
- 本研究提出的判据是**语义保持性**：泄漏的外语词素必须与被替换的中文词**严格同义**，且语法框架完整保留。这是一个更强的条件，也是更直接的证据——若泄漏是随机噪声或纯粹的语言身份漂移，没有理由要求替换项恰好是同义项。
- 本研究据此定义 **SPML（Semantics-Preserving Morphemic Leakage）**：`次词级` + `语义保持` + `语法整合` 三条同时成立。

### 三个缺口的关系

它们不是并列的三个洞，而是层层递进的：**因为判据只看语言身份（C），所以指标只需做到词级（A），而词级指标又不需要访问内部状态、却偏偏只被用在开源模型上（B）。** 换判据会同时改变需要的粒度和可覆盖的模型范围。

---

## 4. 本研究相对文献的定位

| 维度 | 现有工作 | 本研究 |
|---|---|---|
| 粒度 | 行级 / 词级 [1][2] | **词素级 / 词内断点** |
| 判据 | 语言身份不符 [1][8][9] | **语义保持 + 语法整合** |
| 模型 | 开源权重为主 [5][6][7] | **10 个前沿闭源模型** |
| 方法 | 内部激活 / 微调 / 解码干预 | **纯行为学，黑盒可测** |
| 语种对 | 英语为中心的多语 [1] | **汉语为矩阵语言（matrix language）** |
| 结论 | 现象普遍、可缓解 | **主指标近零，但词内断裂在 2.5% 样本中稳定出现** |

必须同时说明本研究**做不到**而文献做得到的事：本研究无法给出机制解释（无内部访问）、无法给出缓解方法、统计功效低。它提供的是一个**可测量的现象定义**与**一批前沿闭源模型上的基线数字**，机制验证需要回到 [5][6][7] 那条开源模型的路线上去做。

---

## 5. 参考文献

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

## 附：检索的局限

1. **只检了 arXiv。** ACL Anthology、ISCA、期刊上可能有未上传 arXiv 的相关工作，尤其是语言学侧的 code-switching 研究传统上更多发表在 *Bilingualism: Language and Cognition* 等期刊。
2. **关键词检索会漏掉换了说法的工作。** 「零命中」证明的是**这个术语**没被用过，不等于这个**现象**没被研究过。上面对缺口 A 的论证依赖的是 [1] 与 [21] 的实际内容，而非仅凭零命中。
3. **检索时点为 2026-08-20**，该领域出论文很快（仅 language confusion 一条线 2025–2026 就有十余篇），结论有时效性。
