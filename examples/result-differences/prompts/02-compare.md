# 02　比较原始输入并固定差异事实（A）

用确定性工具检查表头、键唯一性和规则范围，逐字段记录差异。保留原值、行缺失侧、来源条款和机械类别。

**输入**　已核实的新旧文件、比较键和每字段的政策。

**工具与操作**　执行 `python3 compare.py old.csv new.csv rules.json > artifacts/demo-01/facts.json`，记录退出状态。读取输出并核对差异总数和重复行。

**交付**　每项事实含 id、field、old、new、rule、class 和 context_digest。例中 sample-1 同时有 quantity 和 site 两项。

**通过条件**　返回 0，输出能解析且覆盖所选输入；零差异须有两侧实际参与比较的证据。

**失败或资料不足**　返回 2 或无有效输出，先修输入或规则。不能把部分输出当成比较完成。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（D08、D09、D14、D15、D18）
