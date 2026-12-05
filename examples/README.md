# 四个 Agent 项目的开发参考

| 项目与开发手册 | 原附件中怎样组织 | 原仓库已有 | 本次独立重写 | 所需项目适配 |
| --- | --- | --- | --- | --- |
| [Java 批处理](java-batch/AGENT-WORKFLOW.md) | 主 Agent 调度 15 份提示词 | [作业、JUnit、Maven 配置](java-batch/README.md)和流程说明 | 主角色、15 步指令、失败恢复与独立验收 | 专用作业框架、数据转换器、SpotBugs 与报表。公开覆盖率用 JaCoCo。[46 份附件对照](java-batch/materials.md) |
| [COBOL 源码生成](cobol-generation/AGENT-WORKFLOW.md) | 一个 Agent 配合设计与生成指令、A–D 流程 | [示例源码、COPY、静态检查器](cobol-generation/README.md) | 设计双向核对、布局、调用路径、静态返回码及报告指令；另附目标编译交接 | 方言规则、审查工作簿及目标编译器。[16 份附件对照](cobol-generation/materials.md) |
| [COBOL 离线测试](cobol-offline-tests/AGENT-WORKFLOW.md) | 同一 Agent 负责七步资料生成与自查，执行方另行运行 | [准备包、合成执行驱动、回执检查](cobol-offline-tests/README.md) | 七步资料指令、两份确认报告与合册读回规则，另附执行交接 | 目标环境文件分配、日志基准、故障断言和工作簿导出。[29 份附件对照](cobol-offline-tests/materials.md) |
| [新旧结果差异分析](result-differences/AGENT-WORKFLOW.md) | 调度与逐行两个角色，整批与指定行两个入口 | [比较脚本和差异事实](result-differences/README.md) | 两个角色与入口、八项对照、候选结构校验、调查接收方复算、定向重做 | 正式允许差异清单、完整工作簿和归档入口。[24 份附件对照](result-differences/materials.md) |

## 在新项目里使用

四个项目的脱敏样例实跑记录包含启动任务、每步观察、首次失败、恢复位置与复验结果。按项目查看 [Java 批处理](java-batch/RUN-VALIDATION.md)、[COBOL 源码生成](cobol-generation/RUN-VALIDATION.md)、[COBOL 离线测试](cobol-offline-tests/RUN-VALIDATION.md)、[差异分析和单行重做](result-differences/RUN-VALIDATION.md)。

1. 从上表打开对应手册。把示例目录作为工作区根目录打开，或将其中的 `.github/agents/`、`.github/prompts/`、`prompts/` 和手册一起复制到新项目，并带上准备使用的工具与样例。
2. 替换设计、程序、输入路径和工具入口，约定本次范围及交付物。在 VS Code 聊天框输入 `/`，从补全菜单选中带本项目说明的提示词，再确认角色选择器显示手册中的角色。Java 实测中直接发送同名文字曾保留默认角色；若遇到这种情况，可新建聊天并重新从菜单选择。执行工具前还需使该工作区可信，并确认聊天面板有可用模型。其他客户端可手动载入角色和启动提示词。[角色文件说明](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [启动提示词说明](https://code.visualstudio.com/docs/agent-customization/prompt-files)
3. 先用手册给出的合成任务对照通过和失败条件，再换正式输入。没有工具或实机回执的必需项标为待验证。公开角色和提示词均为独立重写；私藏原件按附件编号查阅。

在仓库根目录运行 `python3 examples/test_examples.py` 检查合成正反例。示例 CI 另用 Java 8 运行 Maven/JUnit/JaCoCo，用 GnuCOBOL 构建主程序并交给测试包核验。
