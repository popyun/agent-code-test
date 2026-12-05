# 项目短稿 / Project brief

[中文项目说明](../README.md) · [English overview](../README.en.md)

## 简历与作品集 · 已完成的 Codex 实跑 / Portfolio · Completed Codex runs

**中文**　设计并在 Codex 验证了四套 Java 与 COBOL 批处理工作流，覆盖编译、离线测试交接和新旧系统输出核对。Java 故障注入中，作业在金额 `100.00` 时收取 `0.00`，独立预期 `2.00` 检出了边界错误。在差异分析中实现按记录键和字段定向重查，并独立比对重查前后的 SHA-256，确认原批事实文件和两份调查候选均保持原样。

**English**　Designed and tested four Codex workflows for Java and COBOL batch builds, offline test handoff and output reconciliation. An independently derived fee of `2.00` caught an injected Java boundary error when the job charged `0.00` on `100.00`. Implemented a targeted recheck by record key and field. Independent before-and-after SHA-256 comparisons confirmed that the original facts file and both reviews were preserved.

[Java 实跑 / Java run](../examples/java-batch/RUN-VALIDATION.md#在哪里失败从哪里恢复) · [COBOL 编译 / COBOL build](../examples/cobol-generation/RUN-VALIDATION.md) · [离线交接 / Offline handoff](../examples/cobol-offline-tests/RUN-VALIDATION.md) · [差异调查与摘要 / Investigation and hashes](../examples/result-differences/RUN-VALIDATION.md#从-readme-复制到两个新-codex-对话)

## Grok API 额度申请 · 拟议评测 / API credit proposal · Proposed Grok evaluation

**中文**　我申请 Grok API 额度，用于评测模型如何调查批处理迁移中的输出差异。本轮尚未执行。我计划沿用 Codex 基线中的合成 CSV、字段规则和校验器，让 Grok 调查同一记录的数量和站点，再按记录键和字段定向重查 `sample-1/site`。两列都出现 `007 → 7`，数量按数值相等，站点按字符不同。校验通过说明候选结构和调查接收方符合规则。要确认站点变化的原因，仍需入站原文和从解析到导出的处理记录。我会记录工具调用、退出码、重试次数和 token 用量，独立比对重查前后原批文件的 SHA-256。

**English**　I am requesting Grok API credits to evaluate how a model investigates discrepancies during a batch migration. This trial has yet to run. I would reuse the Codex baseline’s synthetic CSVs, field rules and checker. Grok would investigate quantity and site, then perform a targeted recheck by record key and field for `sample-1/site`. Both fields show `007 → 7`. The quantities are numerically equal, but the site identifiers differ as strings. A passing check verifies review structure and investigator assignment. Establishing the cause still requires the incoming record and the processing trace through export. I would log tool calls, exit codes, retries and token usage, and independently compare SHA-256 hashes of the original batch files before and after the recheck.

[合成差异事实 / Synthetic comparison facts](../examples/result-differences/validation/readme-codex/facts.json) · [Grok 函数调用 / Grok function calling](https://docs.x.ai/developers/tools/function-calling)
