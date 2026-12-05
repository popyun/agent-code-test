---
name: reanalyze-row
description: "保留已有批次和人工意见，只重新调查指定差异。"
argument-hint: "批次、记录键、字段和重做原因"
agent: diff-coordinator
---

从[指定行重做](../../prompts/08-rerun-row.md)开始。

批次与资料位置：${input:batch}。记录键：${input:id}。字段：${input:field}。重做原因：${input:reason}。

核实键和版本，交给 diff-row，在新修订目录校验指定行，记录上次意见、变化和仍待确认项。汇报本次涉及的编号和范围。
