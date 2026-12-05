# 项目短稿 / Project brief

[中文项目说明](../README.md) · [English overview](../README.en.md)

## 简历与作品集 / Résumé and portfolio

**中文**　设计并验证了四套面向 Java 与 COBOL 批处理的 Agent 工作流，覆盖工程编译、离线测试交接和新旧结果核对。为差异分析设计逐行派工与指定行重跑，用 SHA-256 验证未选中的调查记录保持原样。

**English**　Designed and tested four agent workflows for Java and COBOL batch systems, covering builds, offline test handoff and output reconciliation. Implemented per-field investigation and targeted retries, and verified with SHA-256 that rerunning one field preserved the other review.

[Java 实跑 / Java run](../examples/java-batch/RUN-VALIDATION.md) · [COBOL 编译 / COBOL build](../examples/cobol-generation/RUN-VALIDATION.md) · [离线交接 / Offline handoff](../examples/cobol-offline-tests/RUN-VALIDATION.md) · [单行重跑 / Targeted retry](../examples/result-differences/RUN-VALIDATION.md)

## Grok API 额度申请 / Proposed use of Grok API credits

**中文**　我希望用 Grok API 额度评测模型在遗留批处理系统迁移中的差异调查能力。我已经在 Codex 中验证了四套公开工作流。第一轮 Grok 实验会沿用其中的合成 CSV、字段规则和校验器，让模型分别调查数量和站点，再只重跑站点。两列都从 `007` 变为 `7`，但只有站点按标识符逐字符比较。我会记录工具调用、校验结果、重试次数和 token 用量，并核对原批文件摘要。即使结构校验通过，站点变更的原因也需要入站原文和处理记录才能确认。

**English**　I would use Grok API credits to evaluate how a tool-using model investigates discrepancies during a legacy batch migration. I have tested four public workflows in Codex. The first Grok trial would reuse the synthetic CSVs, field rules and checkers from the reconciliation case. Grok would investigate quantity and site, then revisit only site. Both changed from `007` to `7`, but only the identifier requires a character-for-character match. I would record tool calls, validation results, retries and token usage, and compare the original file hashes after the retry. A review should identify which source records would establish the cause of the site discrepancy.

**评测基线 / Evaluation baseline.** 本仓库发布了 Codex 的实跑证据，Grok 结果待测。The published runs are the Codex baseline. The Grok evaluation is proposed. [合成事实与候选 / Saved inputs and reviews](../examples/result-differences/validation/readme-codex/facts.json) · [Grok 函数调用 / Grok function calling](https://docs.x.ai/developers/tools/function-calling)
