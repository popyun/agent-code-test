---
name: analyze-differences
description: "调度逐行调查，执行比较和结构复核，汇总批次并管理指定行重做。"
argument-hint: "批次、两侧输入、规则、全量或抽查范围、是否恢复"
agent: diff-coordinator
---

按[项目执行手册](../../AGENT-WORKFLOW.md)处理本次任务。

任务资料与范围：${input:task:批次、两侧输入、规则、全量或抽查范围、是否恢复}。

列出总行数及新分析、复用、未分析、检查失败的行，给出政策类别、证据缺口、报告位置和待归档状态。

合成任务示例：用 old.csv、new.csv 和 rules.json 对 sample-1 的全部差异逐行派工，分别核对数量和站点，列出尚缺的设计证据。
