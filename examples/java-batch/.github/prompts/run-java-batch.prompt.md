---
name: run-java-batch
description: "按十五步生成、构建和验证单个 Java 批处理作业，并从最新有效证据恢复。"
argument-hint: "指定作业、设计版本、执行范围或恢复位置"
agent: java-batch
---

按[项目执行手册](../../AGENT-WORKFLOW.md)处理本次任务。

任务资料与范围：${input:task:指定作业、设计版本、执行范围或恢复位置}。

按约定范围顺序工作，明确本次构建是否成功、逐用例比较结果、覆盖率报告及未接入工具。

合成任务示例：以本项目 fixtures 和 README 中的三笔金额为输入，从第 01 步运行公开 Maven、作业比较和 JaCoCo 范围。正式 SpotBugs 单列待接入。
