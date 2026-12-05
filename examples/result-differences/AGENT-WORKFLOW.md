# 新旧结果差异分析 Agent 执行手册

两个角色协作。调度角色负责批次、派工与验收，逐行角色负责对照设计、提出原因并写调查说明。整批分析从 01 开始，已存在批次的定向纠错从最后一个入口开始。

[Agent 定义](.github/agents/diff-coordinator.agent.md) · [任务启动提示词](.github/prompts/analyze-differences.prompt.md) · [逐行角色](.github/agents/diff-row.agent.md) · [指定行重做入口](.github/prompts/reanalyze-row.prompt.md) · [可运行示例](README.md) · [附件编号对照](materials.md)

## 开始一次任务

用 VS Code 打开**本项目目录**作为工作区，选择 `diff-coordinator` 并运行 `/analyze-differences`。在其他客户端也可加载角色正文，再发送启动提示词并填入任务参数。可以从这条任务开始：

> 用 old.csv、new.csv 和 rules.json 对 sample-1 的全部差异逐行派工，分别核对数量和站点，列出尚缺的设计证据。

指定新旧批次、全量或抽查、是否从头重算、可引用的设计版本及复用条件。只有比较值与字段规则进入 compare.py 的摘要；设计摘录、模型、提示词、比较器和策略版本写进运行记录，缺任何一项则不跨批复用。

下文命令均从本项目目录执行。示例以 `artifacts/demo-01` 为本次交付目录，先执行 `mkdir -p artifacts` 和 `mkdir artifacts/demo-01`。如果第二条提示目录已存在，请选择新的编号并同步替换命令中的目录，恢复任务则核对原运行记录后使用原目录。

## 逐步提示词

| 指令 | 对照编号 |
| --- | --- |
| [01　登记批次和分析方式](prompts/01-scope.md) | D01、D03、D04、D07、D14、D17 |
| [02　比较原始输入并固定差异事实（A）](prompts/02-compare.md) | D08、D09、D14、D15、D18 |
| [03　为待分析行准备材料和派工](prompts/03-assign.md) | D02、D03、D17、D20、D21 |
| [04　逐行对照八个角度并提出原因候选（B、C）](prompts/04-investigate.md) | D02、D10–D13、D20、D21 |
| [05　校验逐行候选并定向重试](prompts/05-check.md) | D02、D03、D13、D17、D23 |
| [06　按政策分类并写调查说明（D、E）](prompts/06-report.md) | D03、D08–D12、D16、D18、D19、D22 |
| [07　复核后归档与恢复](prompts/07-archive.md) | D01、D03、D04、D16、D17、D24 |
| [指定行重做　隔离本次改动](prompts/08-rerun-row.md) | D02、D03、D05、D13、D17 |

## 工具和判定

| 工具或角色 | 输入与产物 | 验收范围 |
| --- | --- | --- |
| `compare.py` | 两侧 CSV、rules.json → facts.json | 返回 0 后逐行保留原值、机械类别与摘要；2 为输入或比较条件不合格。 |
| diff-row | 共同范围和行材料 → 每行一个候选 JSON | 八项对照中填写基准与新侧设计、两侧输出与判断、出处；给出候选、疑点、确认法、接收人和短说明。 |
| `check_reviews.py` | facts.json + 候选目录，可选 `--row ID FIELD` | 0 为所选范围结构及接收方一致，1 为候选缺失或不合格，2 为事实输入、行选择或工具故障。事实真实性和业务原因要另审。 |
| 调度角色、接入方导出器及负责人 | B/C/E、政策分类、统计、工作簿 | 对齐分类与调查说明，读回导出结果。只在确认后归档；原型业务枚举、允许差异表和完整工作簿检查按项目接入。 |

#### 试一次指定行和整批校验

以下接在创建运行目录之后执行。候选文件名来自本次事实的摘要；这里恰好与仓库自带的站点样例对应。

```sh
python3 compare.py old.csv new.csv rules.json > artifacts/demo-01/facts.json
mkdir artifacts/demo-01/reviews
cp review-example.json artifacts/demo-01/reviews/d6135a50760995835a21e08f34eebaf38af76b72fd0e567acefcad775f43171e.json
python3 check_reviews.py artifacts/demo-01/facts.json artifacts/demo-01/reviews --row sample-1 site
python3 check_reviews.py artifacts/demo-01/facts.json artifacts/demo-01/reviews
```

指定站点应返回 0；整批应返回 1 并指出缺少数量行。逐行角色补齐数量候选后可重新校验整批。

[已填站点示例](review-example.json)给出了八个固定键和完整 JSON。每侧判断取 `match`、`mismatch`、`unclear-rule`、`missing-evidence`、`irrelevant`。新侧拆分设计缺失时明确记载。每侧先取不一致，再取条款不清、证据不足，剩余有匹配项才记一致。公开接收规则优先找规则负责人或证据提供方解决不清或缺料；有完整依据时按不符侧交新、旧或两侧负责人。两侧均匹配交规则负责人核对允许条件。此规则只分派调查责任，正式的豁免清单和原因类别须接本项目政策。

## 运行记录与恢复

每步交接保留以下字段。工具未运行时写明缺什么，业务判断注明条款和实际观察。运行前已经明确排除的可选项写为范围外，并保留范围依据。

| 对象及修订 | 当前步骤与输入版本 | 调用或复核操作 | 返回码及产物位置 | 断言与结论 | 失败证据、累计重试及恢复位置 |
| --- | --- | --- | --- | --- | --- |
| 填程序或行键 | 填设计、规则、源码或包版本 | 填实际命令或所核对条款 | 记录本次文件与日志 | 通过／失败／待验证／范围外 | 从最早失效的一步接续 |

迁移新项目时保留本目录的 `.github/`、`prompts/` 和本手册，将合成规则、输入位置、工具入口、导出格式及通过条件换成本项目约定。
