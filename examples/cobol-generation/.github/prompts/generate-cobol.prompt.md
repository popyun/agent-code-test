---
name: generate-cobol
description: "按设计生成固定格式 COBOL 和 COPY，核对字段、调用路径及静态报告。"
argument-hint: "目标程序、设计与 COPY 位置、方言及交付范围"
agent: cobol-builder
---

按[项目执行手册](../../AGENT-WORKFLOW.md)处理本次任务。

任务资料与范围：${input:task:目标程序、设计与 COPY 位置、方言及交付范围}。

每一步读取落盘产物。按程序报告实际工具、返回码、问题、静态覆盖范围和目标环境状态。

合成任务示例：用六字节记录核对 DEMO 的字段、COPY 和调用路径，运行本地静态检查并交付审查表。另列目标机编译所需资料。
