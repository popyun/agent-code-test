# 执行结果差异分析附件对照

原会话中有 24 条附件记录，按附件标识去重后为 24 份。下表的编号与本机私藏清单一致。公开对应物为重新编写的示例或流程说明；表内注明各自覆盖的范围。

| 编号 | 原附件用途（通用名称） | 公开版对应内容 |
| --- | --- | --- |
| D01 | 项目级 Agent 指令 | [项目执行手册](AGENT-WORKFLOW.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D02 | 逐行判断 Agent | [逐行角色](.github/agents/diff-row.agent.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D03 | 主流程调度 Agent | [可加载的角色](.github/agents/diff-coordinator.agent.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D04 | 整批分析入口提示词 | [整批启动提示词](.github/prompts/analyze-differences.prompt.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D05 | 指定行重做入口提示词 | [指定行重做提示词](.github/prompts/reanalyze-row.prompt.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D06 | 编辑器设置 | 原件仅私藏，公开版仅登记用途 |
| D07 | 统一启动脚本 | [合成比较示例](README.md) |
| D08 | 流程及字段比较政策 | [合成字段规则](rules.json) |
| D09 | 判定枚举 | [合成字段规则](rules.json) |
| D10 | 说明字段约束 | [04　逐行对照八个角度并提出原因候选（B、C）](prompts/04-investigate.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D11 | 设计对照结果结构 | [八项对照样例](review-example.json) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D12 | 原因候选结果结构 | [原因候选样例](review-example.json) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D13 | AI 输出的结构与枚举校验 | [结构与调查接收方校验器](check_reviews.py) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D14 | 输入范围及有效性校验 | [公开脚本的比较与记录逻辑](compare.py) |
| D15 | 公共读取和状态记录 | [公开脚本的比较与记录逻辑](compare.py) |
| D16 | 最终工作簿核对 | [06　按政策分类并写调查说明（D、E）](prompts/06-report.md)；原格式仅私藏 |
| D17 | 各阶段执行与恢复入口 | [项目执行手册](AGENT-WORKFLOW.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D18 | 差异汇总与分类 | [公开脚本的比较与记录逻辑](compare.py) |
| D19 | 按规则判定差异类别 | [06　按政策分类并写调查说明（D、E）](prompts/06-report.md) · [公开脚本的比较与记录逻辑](compare.py) |
| D20 | 从设计资料提取相关内容 | [03　为待分析行准备材料和派工](prompts/03-assign.md) · [原型分工与复核](../../docs/cases/result-differences.md) |
| D21 | 按差异行准备分析材料 | [公开脚本的比较与记录逻辑](compare.py) |
| D22 | 工作簿生成器 | [06　按政策分类并写调查说明（D、E）](prompts/06-report.md)；原格式仅私藏 |
| D23 | 全流程回归脚本 | [合成回归用例](../test_examples.py) |
| D24 | 项目使用手册 | [合成比较示例](README.md) |
