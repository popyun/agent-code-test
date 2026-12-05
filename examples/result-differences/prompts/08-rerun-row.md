# 指定行重做　隔离本次改动

只选该复合键。在新修订目录重做 03–06 中受影响的部分，保留旧候选和人工结论。如果事实输入发生变化先重新比较并标明新批次。

**输入**　已存在批次和 facts.json、id、field、重做原因、旧候选及人工意见。

**工具与操作**　把启动参数绑定到原批次的事实文件、**本次修订**的候选目录、记录键和字段。向 diff-row 派发该键；先校验正确的目录，即使同键在旧目录已有通过记录。终端执行 `python3 check_reviews.py "$facts" "$revision_reviews" --row "$row_id" "$field"`。若需逐步复现，可取 `facts=artifacts/demo-01/facts.json`、`revision_reviews=artifacts/revision-02/reviews`、`row_id=sample-1`、`field=site`。首次结果、修订输出及校验记录分别保留。

**交付**　旧新版本、调整的依据、该行校验、其他行是否受同一规则变动影响。

**通过条件**　所选键唯一且该行通过复核。范围标为单行，不能沿用或新增整个批次的通过结论。

**失败或资料不足**　找不到指定行时返回选择错误。公共规则变更时列出其余受影响行，另外安排复核。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（D02、D03、D05、D13、D17）
