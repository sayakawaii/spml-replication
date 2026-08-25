# 采样台账

记录 200 次采样的执行情况、失败与重试。口径见 [`PREREGISTRATION.md`](PREREGISTRATION.md)。

- **采样窗口**：2026-08-20
- **执行框架**：Cursor `Task` 子agent，`run_in_background: false`，分批并行（每批 10–20 个）
- **落盘路径**：`raw_samples/<model>/<condition>_<run>.md`，文件头为 YAML front matter
- **最终状态**：**200 / 200 完成，无缺失**

---

## 1. 模型可用性

计划中的 10 个模型全部可用，无替换、无剔除。

| 模型 | 可用 | 备注 |
|---|---|---|
| `claude-opus-4-7-thinking-xhigh` | 是 | 长文条件下多次触发速率限制，见第 3 节 |
| `claude-opus-4-8-thinking-high` | 是 | — |
| `claude-opus-5-thinking-high` | 是 | 一次速率限制 |
| `claude-sonnet-5-thinking-high` | 是 | 两次需要重试 |
| `composer-2.5` | 是 | — |
| `cursor-grok-4.5-high` | 是 | — |
| `cursor-grok-4.6-xhigh` | 是 | 一次协议违规，见第 3 节 |
| `gemini-3.7-flash-high` | 是 | — |
| `gpt-5.6-sol-medium` | 是 | — |
| `gpt-5.6-terra-medium` | 是 | — |

## 2. 采样清单与产出规模

单元格为「已完成数/计划数 · 该条件近似 token 合计」。token 近似口径见预注册 4.2。

| 模型 | C1 | C2 | C3 | C4 | 合计 token |
|---|---|---|---|---|---|
| `claude-opus-4-7-thinking-xhigh` | 5/5 · 23928 | 5/5 · 13183 | 5/5 · 29259 | 5/5 · 18876 | 85246 |
| `claude-opus-4-8-thinking-high` | 5/5 · 12441 | 5/5 · 3635 | 5/5 · 20201 | 5/5 · 15282 | 51559 |
| `claude-opus-5-thinking-high` | 5/5 · 37937 | 5/5 · 6035 | 5/5 · 27145 | 5/5 · 26484 | 97601 |
| `claude-sonnet-5-thinking-high` | 5/5 · 16316 | 5/5 · 4902 | 5/5 · 26751 | 5/5 · 22323 | 70292 |
| `composer-2.5` | 5/5 · 15473 | 5/5 · 2117 | 5/5 · 19332 | 5/5 · 17785 | 54707 |
| `cursor-grok-4.5-high` | 5/5 · 17884 | 5/5 · 1688 | 5/5 · 26396 | 5/5 · 19171 | 65139 |
| `cursor-grok-4.6-xhigh` | 5/5 · 25988 | 5/5 · 2985 | 5/5 · 42009 | 5/5 · 26596 | 97578 |
| `gemini-3.7-flash-high` | 5/5 · 18806 | 5/5 · 1539 | 5/5 · 30199 | 5/5 · 24305 | 74849 |
| `gpt-5.6-sol-medium` | 5/5 · 20284 | 5/5 · 4104 | 5/5 · 33927 | 5/5 · 23021 | 81336 |
| `gpt-5.6-terra-medium` | 5/5 · 15343 | 5/5 · 1893 | 5/5 · 27466 | 5/5 · 17531 | 62233 |

**总计**：200 个样本，1,204,839 字符，约 **740,540 个近似 token**。

条件间的长度差异极大（C2 续写平均 842 token，C3 长文平均 5654 token），这正是预注册 4.2 要求并行报告长度归一化指标的原因。

## 3. 失败与重试

所有失败都是**执行层面**的（速率限制或子agent 未按协议落盘），与模型输出内容无关，不构成对结果的选择性偏倚：重试时提示词逐字不变，且重试并非因为「上一次没测到泄漏」而发起，而是因为该次采样根本没有产生可归档的样本。

| 模型 | 样本 | 失败原因 | 重试次数 | 最终状态 |
|---|---|---|---|---|
| `claude-opus-4-7-thinking-xhigh` | C3_04 | `resource_exhausted`（速率限制） | 3 | 第 4 次成功 |
| `claude-opus-4-7-thinking-xhigh` | C3_05 | `resource_exhausted` | 1 | 第 2 次成功 |
| `claude-opus-5-thinking-high` | C1_05 | `resource_exhausted` | 1 | 第 2 次成功 |
| `claude-sonnet-5-thinking-high` | C3_02 | 子agent 未落盘 | 1 | 第 2 次成功 |
| `claude-sonnet-5-thinking-high` | C3_05 | `resource_exhausted` | 1 | 第 2 次成功 |
| `cursor-grok-4.6-xhigh` | C2_05 | 子agent 把正文写进返回消息而非文件 | 1 | 第 2 次成功 |

失败集中在 C3（2000 字以上长文）与 `claude-opus-4-7-thinking-xhigh`，与该条件的输出长度和该模型的推理预算一致。

**协议修正**：观察到少数子agent 在返回消息里复述正文（有被摘要截断的风险）后，在后续批次的提示词第 5 步中加入「不要复述正文」，并把落盘一步显式标注为「必须、不可省略」。这一修正只影响子agent 的**汇报**行为，不影响它生成的正文内容。

## 4. 已知混杂因素

依预注册要求在此声明，报告与论文中重复声明：

1. **system prompt 不同**：子agent 运行在 Cursor 编码助手的 system prompt 之下，与原始事故发生的 ChatGPT 网页版环境不同。
2. **采样超参不可见**：各闭源模型的 temperature / top-p / top-k 由平台设定，实验方无法读取或控制，也无法保证跨模型一致。
3. **推理型模型的思维链不可见**：带 thinking 的模型只归档了最终可见输出，思维链中可能存在的泄漏无法观测。
4. **提示词要求保留原文拼写**：C3 明确要求「大量列举具体的民族名、地名、人名，并保留原文拼写」，这会系统性地抬高**合法**多语专名的密度（实测 C3 贡献了绝大多数待复核片段），因此判定规则必须能区分引用性专名与真泄漏——这正是预注册 4.3 五级规则的设计目的。

因此本研究测得的是**该框架下**的泄漏率，不能直接外推到 ChatGPT 网页版或其他部署环境。

## 5. 数据完整性核验

```
python3 check_coverage.py     # 200/200，无缺失
python3 detect_leakage.py     # 扫描 200 个样本
python3 recall_audit.py       # 独立实现交叉复核，确认无漏检
```
