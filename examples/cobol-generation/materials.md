# COBOL 源码生成附件对照

原会话中有 16 条附件记录，按附件标识去重后为 16 份。下表的编号与本机私藏清单一致。公开对应物为重新编写的示例或流程说明；表内注明各自覆盖的范围。

| 编号 | 原附件用途（通用名称） | 公开版对应内容 |
| --- | --- | --- |
| C01 | 主 Agent 定义 | [可加载的角色](.github/agents/cobol-builder.agent.md) · [设计与原件对照](../../docs/cases/cobol-generation.md) |
| C02 | 编辑器任务与工程入口 | [项目执行手册](AGENT-WORKFLOW.md) · [公开示例与使用说明](README.md) |
| C03 | 将审查记录导出工作簿 | [06　交付逐程序报告和待确认清单](prompts/06-report.md) · 原格式仅私藏，案例说明审查记录的用途 |
| C04 | 固定格式源码静态检查器 | [限定范围的重写检查器](check_source.py) |
| C05 | 检查器的用法和返回码 | [05　运行静态工具并解释检查范围](prompts/05-static.md) · [静态检查与目标机交接](../../docs/validation/cobol.md) |
| C06 | 检查规则配置 | [限定范围的重写检查器](check_source.py) |
| C07 | 静态检查回归用例 | [合成正反例](../test_examples.py) |
| C08 | 按设计生成 COBOL 的提示词 | [04　生成固定格式候选程序并沿入口复读](prompts/04-generate.md) · [合成 COBOL 程序](DEMO.cbl) |
| C09 | 设计书范例 | [设计与原件对照](../../docs/cases/cobol-generation.md) |
| C10 | 整理设计、编辑规则与 COPY 的提示词 | [02　拆分设计并双向核对字段编辑](prompts/02-map-design.md)、[03　核对 COPY 与使用者](prompts/03-layout.md) · [设计与原件对照](../../docs/cases/cobol-generation.md) |
| C11 | 分阶段生成、审查与恢复流程 | [项目执行手册](AGENT-WORKFLOW.md) · [设计与原件对照](../../docs/cases/cobol-generation.md) |
| C12 | 迁移及源码生成规则 | [04　生成固定格式候选程序并沿入口复读](prompts/04-generate.md) · [静态检查与目标机交接](../../docs/validation/cobol.md) |
| C13 | 代码与固定列格式约定 | [合成 COBOL 程序](DEMO.cbl) |
| C14 | 程序骨架 | [合成 COBOL 程序](DEMO.cbl) |
| C15 | 字段编辑对照表样例 | [六字节合成布局](ITEMREC.cpy) |
| C16 | 导入与使用说明 | [公开示例与使用说明](README.md) |
