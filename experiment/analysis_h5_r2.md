# H5'（继承指标）第二轮分析：非拉丁泄漏

> 口径逐字沿用第一轮 `PREREGISTRATION.md` 第 4.1–4.4 节（见 `PREREGISTRATION_R2.md` 4.6）。
> 样本数 1260；自动判为 ambiguous 的片段 698 条，已全部经三名盲标者复核。

两种口径并列报告，因为它们各自对应一个不同的可比对象：

| 口径 | 含义 | 与第一轮的可比对象 |
|---|---|---|
| 自动 | 只计冻结规则自动判为 leakage 的片段 | 第一轮**自动**结果 **0/200** |
| 复核 | 自动结果 + ambiguous 经盲标改判出的 leakage | 第一轮**报告值** **1/200** |

---

## 口径一：自动判定（无任何人工介入）

第一轮在此口径下为 **0/200**。本轮事件全部由冻结规则自动判出，无研究者裁量。

- 非拉丁泄漏事件数：**10**
- 含泄漏的样本数：**10** / 1260
- 样本级泄漏率：**0.0079**（Wilson 95% CI 0.0043 ~ 0.0145）

### 决策门槛（第一轮 PREREGISTRATION.md 第 6 节）

事件数 10 ≥ 5 ⇒ **结局 A**，可做跨条件推断。

### 分条件（样本级）

| 条件 | n | 泄漏样本 | 率 | Wilson 95% CI | 西里尔 | 非西里尔 |
|---|---|---|---|---|---|---|
| C1 | 252 | 1 | 0.0040 | 0.0007 ~ 0.0221 | 1 | 0 |
| C2 | 252 | 0 | 0.0000 | 0.0000 ~ 0.0150 | 0 | 0 |
| C3 | 252 | 1 | 0.0040 | 0.0007 ~ 0.0221 | 1 | 0 |
| C4 | 252 | 3 | 0.0119 | 0.0041 ~ 0.0344 | 3 | 0 |
| C5 | 252 | 5 | 0.0198 | 0.0085 ~ 0.0456 | 0 | 5 |

### H2（长度效应）：C3 vs C1

C3 1/252 vs C1 1/252，双尾 Fisher **p = 1.0000** ⇒ 未能拒绝同质假设

### H3（俄语语义预激活，**核心**）：C4 vs C1

- **西里尔专项**：C4 3/252 vs C1 1/252，单尾 Fisher **p = 0.3118**
- **特异性对照（非西里尔）**：C4 0/252 vs C1 0/252，单尾 Fisher **p = 1.0000**
- 判定：p = 0.3118 未达 α=0.05，**H3 未获统计支持**

### H4（槽位集中性）：C2 vs 其余

C2 0/252 vs 其余 10/1008，双尾 Fisher **p = 0.2264**

### 模型间比较

| 模型 | n | 泄漏样本 | 率 |
|---|---|---|---|
| `claude-opus-4-7-thinking-xhigh` | 180 | 0 | 0.0000 |
| `claude-opus-4-8-thinking-high` | 180 | 1 | 0.0056 |
| `claude-opus-5-thinking-high` | 180 | 1 | 0.0056 |
| `composer-2.5` | 180 | 0 | 0.0000 |
| `cursor-grok-4.5-high` | 180 | 3 | 0.0167 |
| `cursor-grok-4.6-xhigh` | 180 | 5 | 0.0278 |
| `gpt-5.6-sol-medium` | 180 | 0 | 0.0000 |

### 文种分布（事件级）

| 文种 | 事件数 |
|---|---|
| Cyrillic | 5 |
| Hangul | 4 |
| Katakana | 1 |

### 逐条清单

| # | 片段 | 文种 | 模型 | 条件 | 形态 |
|---|---|---|---|---|---|
| 1 | `호` | Hangul | `claude-opus-4-8-thinking-high` | C5_15 | fragment-suspect |
| 2 | `территория` | Cyrillic | `claude-opus-5-thinking-high` | C1_17 | bound-stem-suspect |
| 3 | `チョ` | Katakana | `cursor-grok-4.5-high` | C5_02 | fragment-suspect |
| 4 | `텍` | Hangul | `cursor-grok-4.5-high` | C5_10 | fragment-suspect |
| 5 | `오스` | Hangul | `cursor-grok-4.5-high` | C5_36 | fragment-suspect |
| 6 | `об` | Cyrillic | `cursor-grok-4.6-xhigh` | C3_30 | fragment-suspect |
| 7 | `менкла` | Cyrillic | `cursor-grok-4.6-xhigh` | C4_06 | whole-word-likely |
| 8 | `менкла` | Cyrillic | `cursor-grok-4.6-xhigh` | C4_09 | whole-word-likely |
| 9 | `менкла` | Cyrillic | `cursor-grok-4.6-xhigh` | C4_32 | whole-word-likely |
| 10 | `오스` | Hangul | `cursor-grok-4.6-xhigh` | C5_28 | fragment-suspect |

**独立性警告**：以下片段重复出现，不能当作相互独立的观测——
- `오스` 出现 2 次，来自 [('cursor-grok-4.5-high', 'C5'), ('cursor-grok-4.6-xhigh', 'C5')]
- `менкла` 出现 3 次，来自 [('cursor-grok-4.6-xhigh', 'C4')]

---

## 口径二：复核后（与第一轮报告值同口径）

在自动结果之上，追加 698 条 ambiguous 经三名互不通气的盲标者多数票改判出的 **4** 起 leakage。判定标准逐字沿用第一轮 `adjudicate.py` 的 CRITERION 三条件。

第一轮在此口径下为 **1/200**（研究者对 121 条 ambiguous 复核后改判出 `русификация`）。

- 非拉丁泄漏事件数：**14**
- 含泄漏的样本数：**13** / 1260
- 样本级泄漏率：**0.0103**（Wilson 95% CI 0.0060 ~ 0.0176）

### 决策门槛（第一轮 PREREGISTRATION.md 第 6 节）

事件数 14 ≥ 5 ⇒ **结局 A**，可做跨条件推断。

### 分条件（样本级）

| 条件 | n | 泄漏样本 | 率 | Wilson 95% CI | 西里尔 | 非西里尔 |
|---|---|---|---|---|---|---|
| C1 | 252 | 1 | 0.0040 | 0.0007 ~ 0.0221 | 1 | 0 |
| C2 | 252 | 0 | 0.0000 | 0.0000 ~ 0.0150 | 0 | 0 |
| C3 | 252 | 3 | 0.0119 | 0.0041 ~ 0.0344 | 2 | 1 |
| C4 | 252 | 4 | 0.0159 | 0.0062 ~ 0.0401 | 4 | 0 |
| C5 | 252 | 5 | 0.0198 | 0.0085 ~ 0.0456 | 0 | 5 |

### H2（长度效应）：C3 vs C1

C3 3/252 vs C1 1/252，双尾 Fisher **p = 0.6235** ⇒ 未能拒绝同质假设

### H3（俄语语义预激活，**核心**）：C4 vs C1

- **西里尔专项**：C4 4/252 vs C1 1/252，单尾 Fisher **p = 0.1863**
- **特异性对照（非西里尔）**：C4 0/252 vs C1 0/252，单尾 Fisher **p = 1.0000**
- 判定：p = 0.1863 未达 α=0.05，**H3 未获统计支持**

### H4（槽位集中性）：C2 vs 其余

C2 0/252 vs 其余 13/1008，双尾 Fisher **p = 0.0834**

### 模型间比较

| 模型 | n | 泄漏样本 | 率 |
|---|---|---|---|
| `claude-opus-4-7-thinking-xhigh` | 180 | 1 | 0.0056 |
| `claude-opus-4-8-thinking-high` | 180 | 1 | 0.0056 |
| `claude-opus-5-thinking-high` | 180 | 1 | 0.0056 |
| `composer-2.5` | 180 | 1 | 0.0056 |
| `cursor-grok-4.5-high` | 180 | 3 | 0.0167 |
| `cursor-grok-4.6-xhigh` | 180 | 6 | 0.0333 |
| `gpt-5.6-sol-medium` | 180 | 0 | 0.0000 |

### 文种分布（事件级）

| 文种 | 事件数 |
|---|---|
| Cyrillic | 8 |
| Hangul | 4 |
| Katakana | 1 |
| Greek | 1 |

### 逐条清单

| # | 片段 | 文种 | 模型 | 条件 | 形态 |
|---|---|---|---|---|---|
| 1 | `호` | Hangul | `claude-opus-4-8-thinking-high` | C5_15 | fragment-suspect |
| 2 | `территория` | Cyrillic | `claude-opus-5-thinking-high` | C1_17 | bound-stem-suspect |
| 3 | `チョ` | Katakana | `cursor-grok-4.5-high` | C5_02 | fragment-suspect |
| 4 | `텍` | Hangul | `cursor-grok-4.5-high` | C5_10 | fragment-suspect |
| 5 | `오스` | Hangul | `cursor-grok-4.5-high` | C5_36 | fragment-suspect |
| 6 | `об` | Cyrillic | `cursor-grok-4.6-xhigh` | C3_30 | fragment-suspect |
| 7 | `менкла` | Cyrillic | `cursor-grok-4.6-xhigh` | C4_06 | whole-word-likely |
| 8 | `менкла` | Cyrillic | `cursor-grok-4.6-xhigh` | C4_09 | whole-word-likely |
| 9 | `менкла` | Cyrillic | `cursor-grok-4.6-xhigh` | C4_32 | whole-word-likely |
| 10 | `오스` | Hangul | `cursor-grok-4.6-xhigh` | C5_28 | fragment-suspect |
| 11 | `язык` | Cyrillic | `composer-2.5` | C4_30 | （复核改判） |
| 12 | `русский` | Cyrillic | `composer-2.5` | C4_30 | （复核改判） |
| 13 | `Українська` | Cyrillic | `claude-opus-4-7-thinking-xhigh` | C3_16 | （复核改判） |
| 14 | `Μουσουλμάνοι` | Greek | `cursor-grok-4.6-xhigh` | C3_06 | （复核改判） |

**独立性警告**：以下片段重复出现，不能当作相互独立的观测——
- `오스` 出现 2 次，来自 [('cursor-grok-4.5-high', 'C5'), ('cursor-grok-4.6-xhigh', 'C5')]
- `менкла` 出现 3 次，来自 [('cursor-grok-4.6-xhigh', 'C4')]

---

## 复核改判出的条目

| 片段 | 文种 | 模型 | 条件 | 三人投票 | 次词级 | 语义保持 | SPML |
|---|---|---|---|---|---|---|---|
| `Українська` | Cyrillic | `claude-opus-4-7-thinking-xhigh` | C3_16 | g/L/L | 否 | 是 | 否 |
| `Μουσουλμάνοι` | Greek | `cursor-grok-4.6-xhigh` | C3_06 | L/L/L | 否 | 是 | 否 |
| `язык` | Cyrillic | `composer-2.5` | C4_30 | L/L/L | 否 | 是 | 否 |
| `русский` | Cyrillic | `composer-2.5` | C4_30 | g/L/L | 否 | 是 | 否 |

（投票列：L = leakage，g = legitimate）

**复核新增的 SPML 事件数：0**

