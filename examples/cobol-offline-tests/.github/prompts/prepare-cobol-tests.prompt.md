---
name: prepare-cobol-tests
description: "从设计独立准备测试资料，复读物理文件，交给执行方并核对回执。"
argument-hint: "程序、设计版本、资料包范围、是否已有可执行文件或回执"
agent: cobol-packet
---

按[项目执行手册](../../AGENT-WORKFLOW.md)处理本次任务。

任务资料与范围：${input:task:程序、设计版本、资料包范围、是否已有可执行文件或回执}。

输出 READY 与 HELD 编号、两份确认记录、资料交付状态和实机执行状态，分别写出依据。

合成任务示例：为 cases.json 中的四条用例检查依据和物理字节，并在本次目录生成包。未提供可执行文件，先交付资料，列出待回传的结果。
