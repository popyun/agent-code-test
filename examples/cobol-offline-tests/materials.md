# COBOL 离线测试资料附件对照

原会话中有 29 条附件记录，按附件标识去重后为 29 份。下表的编号与本机私藏清单一致。公开对应物为重新编写的示例或流程说明；表内注明各自覆盖的范围。

| 编号 | 原附件用途（通用名称） | 公开版对应内容 |
| --- | --- | --- |
| T01 | 项目级 Agent 指令 | [项目执行手册](AGENT-WORKFLOW.md) · [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
| T02 | 测试资料生成 Agent 定义 | [可加载的角色](.github/agents/cobol-packet.agent.md) · [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
| T03 | 按程序与用例记录执行会话 | [08　按需执行已构建程序并验收回执](prompts/08-run-and-verify.md) · [独立的合成执行驱动](run_demo.py)，限本示例接口 |
| T04 | 单程序执行入口 | [独立的合成执行驱动](run_demo.py)，限本示例接口 |
| T05 | 全程序执行入口 | [08　按需执行已构建程序并验收回执](prompts/08-run-and-verify.md) · [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
| T06 | 目标系统原生进程、文件控制 | 原件仅私藏，公开版仅登记用途 |
| T07 | 执行侧通用函数 | [独立的合成执行驱动](run_demo.py)，限本示例接口 |
| T08 | 执行驱动模板生成 | [独立的合成执行驱动](run_demo.py)，限本示例接口 |
| T09 | 目标环境运行和结果判断 | [独立的合成执行驱动](run_demo.py)，限本示例接口 |
| T10 | 资料生成统一入口 | [测试包准备与回执校验](packet.py) |
| T11 | 运行环境的文件分配约定 | [公开文件协议](README.md) |
| T12 | 用例表格导出 | [07　分开交付用例表和资料核对表](prompts/07-deliver.md)；原格式仅私藏 |
| T13 | 确认结果表格导出 | [07　分开交付用例表和资料核对表](prompts/07-deliver.md)；原格式仅私藏 |
| T14 | 生成侧基础函数 | [测试包准备与回执校验](packet.py) |
| T15 | 生成侧通用入口 | [测试包准备与回执校验](packet.py) |
| T16 | 固定长记录构造及配置检查 | [测试包准备与回执校验](packet.py) |
| T17 | 记录布局与字节检查 | [测试包准备与回执校验](packet.py) |
| T18 | 核对报告生成 | [07　分开交付用例表和资料核对表](prompts/07-deliver.md) · [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
| T19 | 用例和设计依据之间的契约检查 | [03　把每个判断写成可复查的断言](prompts/03-review-assertions.md) · [合成用例及规则](cases.json) |
| T20 | 契约校验历史备份 | 原件仅私藏，公开版仅登记用途 |
| T21 | 资料定义与物理记录生成 | [合成用例及规则](cases.json) |
| T22 | 日志基准及拒绝负例 | [03　把每个判断写成可复查的断言](prompts/03-review-assertions.md) · [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
| T23 | 按程序生成测试资料 | [测试包准备与回执校验](packet.py) |
| T24 | 保存后重读与验证 | [06　从磁盘读回字段、字节和预期](prompts/06-readback.md) · [测试包准备与回执校验](packet.py) |
| T25 | 测试执行手册 | [公开文件协议](README.md) |
| T26 | 编码及换行约定 | [公开文件协议](README.md) |
| T27 | 资料定义和状态判定规范 | [04　划分可执行、保留和范围外用例](prompts/04-disposition.md) · [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
| T28 | 测试用例工作簿模板 | [07　分开交付用例表和资料核对表](prompts/07-deliver.md) · [合成用例及规则](cases.json) |
| T29 | 生成代码共通注意事项 | [离线资料与执行判定](../../docs/cases/cobol-offline-tests.md) |
