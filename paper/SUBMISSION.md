# arXiv 提交说明

投稿包：`arxiv_submission.tar.gz`（463 KB）。已在干净目录中从压缩包重新编译验证：
0 错误、0 缺字、37 页。

---

## 一、提交时的字段

### Processor（提交系统会让你选）

**必须选 `xelatex`。** 选 pdflatex 会失败——正文里有西里尔、希腊、汉字、韩文、
片假名五种文字。

### Title

```
Semantics-Preserving Morphemic Leakage: A Preregistered Two-Round Study of Intra-Word Cross-Script Splitting in Frontier LLMs
```

### Authors

```
Minghe Huang
```

### Comments（非英文投稿必填，用来声明语言）

```
37 pages. Bilingual submission: full English version followed by the Chinese original, per arXiv's non-English language policy. All prompts, 1460 raw samples, detectors, blind annotations and analysis code are released.
```

### 分类

- **Primary：`cs.CL`**（Computation and Language）
- 建议 cross-list：`cs.AI`

本文是实证测量研究，**不是** survey 也不是 position paper，因此不受 2025 年 10 月
起「CS 综述/立场论文需附同行评议证明」那条规定的约束。

### Abstract（元数据字段，纯 ASCII）

arXiv 元数据字段**只接受 ASCII**，且**摘要超过 1920 字符会被直接拒收**。下面这版
已去掉西里尔与汉字例子（正文中保留），实测 **1907 字符、零非 ASCII 字符**，可直接
粘贴：

```
Work on language confusion in LLMs measures failures at the line or word level, diagnosing them by one criterion: output language differs from the intended one. We argue this discards the most informative cases. We report an incident in which a frontier model writing Chinese emitted a Russian stem -- not a word -- into the verb slot of a Chinese resultative frame, then finished grammatically. The leaked unit is sub-lexical, strictly synonymous with the Chinese word it displaced, and syntactically integrated. We name this class SPML (Semantics-Preserving Morphemic Leakage) and propose semantic preservation, not language mismatch, as its criterion.

Round one (200 samples, 10 closed-source models) gave non-Latin leakage 1/200 and SPML 0/200, but a post-hoc scan of the Han/Latin boundary found intra-word cross-script splits in 2.5% of samples: items severed mid-word, a transliteration prefix followed directly by source-language orthography, the shared onset never duplicated.

Round two preregistered that 2.5%: 1260 samples, three mutually blind annotators (kappa = 0.93). It replicates: 44/1008 = 4.37% (95% CI 3.27-5.81%, p < 1e-6). A mechanism arm saturating transliteration demand raises it to 19.05%, inducing splitting in a model with zero prior events. Two claims are withdrawn: this is not general to LLMs (4 of 7 models split zero times in 1008 samples, one reaches 22.2%), and the length confound stays unexcluded because our preregistered denominator collapses in the mechanism arm.

Cross-tabulating the 14 non-Latin events by the first two SPML criteria gives an anti-correlated table: the 9 sub-lexical events all fail semantic preservation, the 5 semantics-preserving events are all whole-word. SPML remains 0 across 1460 samples, so what we confirmed may be orthographic switching, not semantic leakage.

The three blind annotators are themselves LLMs from the models under test.
```

粘贴时注意：不要从 PDF 里复制（会混进弯引号、长破折号等非 ASCII 字符，触发
"Bad character(s) in field" 报错）。直接用上面这段纯文本。

### License

建议 `CC BY 4.0` 或 arXiv 默认的 non-exclusive license，二者都不影响后续投稿期刊。

---

## 二、提交前必须处理的两件事

### 1. 数据与代码的公开链接（阻塞项）

arXiv 的格式政策明确要求：**"Links to code or data sets must resolve to a publicly
available repository"**。

论文中多处声明「全部数据与代码公开」（摘要末尾、第 10 节可复现性、AI 声明第 4 条），
但**目前没有任何可解析的公开 URL**。这在 moderation 阶段可能被退回。

处理办法二选一：

- **建公开仓库**（推荐）：把 `llm-research/` 传到 GitHub 或 Zenodo，然后在
  `paper_en.tex` 的 Reproducibility 节和 `paper_zh.tex` 的可复现性节各加一行仓库
  地址。告诉我地址，我来改并重新编译打包。
- **改措辞**：如果暂时不公开，需要把「released」改成如实的表述（例如「available
  from the author on request」）。声明公开却给不出链接，比不声明更容易出问题。

1460 个原始样本体积较大，不适合塞进 arXiv 的 ancillary files，所以走外部仓库更合适。

### 2. 背书（endorsement）

arXiv 在 2026-01-21 收紧了政策：**机构邮箱不再单独构成背书资格**。现在只有两条路：

1. 机构邮箱 **且** 已在该背书域有过被接收的论文；
2. 找一位在 `cs.CL` 有背书权限的已发表作者做个人背书。

`minghe.huang@outlook.com` 是个人邮箱，因此**第一条路走不通**，需要走第二条。建议
在提交前先联系一位 cs.CL 领域的作者。arXiv 工作人员不提供背书。

---

## 三、已完成的合规核查

| 项目 | 要求 | 状态 |
|---|---|---|
| 字号 | 10--14 pt | 11 pt |
| 页边距 | 最小 1 英寸 | 1 英寸（geometry） |
| 行距 | 单倍 | 单倍 |
| 行号 / 水印 / 边注 / 高亮 | 不允许 | 无 |
| 英文版在前 | 2026-02-11 起强制 | 英文 1--19 页，中文 20--37 页 |
| 参考文献完整 | 必须 | 22 条，全部经 arXiv API 核验存在且标题作者匹配 |
| 机器可读 | 必须 | 文本层可提取，多文种例子提取后仍准确 |
| 源码格式 | LaTeX 优先 | XeLaTeX 源码 + 字体，无预编译 PDF、无 .aux/.log |
| 文件名 | 无空格/特殊字符 | 合规 |
| AI 使用声明 | 重大使用须报告 | 第 10 节（英）/ 第 10 节（中） |

### 引用真实性

22 条参考文献全部通过 arXiv API 逐条核验（存在性 + 标题片段 + 首作者姓氏），
0 条幻觉引用。核验脚本与原始结果见 `anc/verify_refs.py`、`anc/refs_verification.json`。

这一项现在关系重大：arXiv 自 2026 年 5 月起对「未经核查的 AI 生成内容」（幻觉引用、
残留的聊天机器人元评论）实施**一年封禁**。我另外扫描了全文，未发现任何元评论、
占位符或未填数字。

---

## 四、包内容

```
main.tex              主文件（\input 其余部分）
preamble.tex          XeLaTeX 配置：多文种字体、arXiv 格式约束
paper_en.tex          英文全文
paper_zh.tex          中文全文
refs.tex              共用参考文献表
DejaVuSerif.ttf       西里尔/希腊字形（Termes 不含西里尔）
DejaVuSerif-Bold.ttf
anc/                  辅助材料（arXiv ancillary files 约定目录）
  verify_refs.py        引用核验脚本
  refs_verification.json  核验结果
  check_scripts.py      检查非拉丁片段是否都套了字体宏
  check_numbers.py      论文数字与流水线输出对账
  wrap_splitwords.py    断裂词的 \splitword 包裹工具
```

字体随包附带是有意为之：arXiv 的 TeX Live 几乎不向 fontconfig 注册字体，按字体名
查找会失败，因此用 `Path=./` 按文件名加载。DejaVu 的授权允许再分发。中文（Fandol）、
假名（HaranoAji）、韩文（Baekmuk）三种字体 TeX Live 自带，无需附带。

本地重编译：

```bash
tar xzf arxiv_submission.tar.gz -C /tmp/build && cd /tmp/build
xelatex main && xelatex main
```
