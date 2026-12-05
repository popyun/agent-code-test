# Agent Code & Test

**Agent 代码生成与测试助手：让生成、检查、测试和修正有明确的依据与边界。**

[English](README.en.md) · [产品需求](docs/product-requirements.zh-CN.md) · [架构](docs/architecture.md) · [迭代记录](CHANGELOG.md) · [验证说明](docs/verification.md)

Agent Code & Test 探索怎样把 AI 辅助代码生成组织成可审查、可追溯的工程流程：从需求与规则出发生成候选代码，使用真实工具检查，再以独立确认的预期验证实际行为。源码修正、依赖变化和任务恢复都不能沿用过期的“通过”结论。

**当前阶段：产品规格 2.2 + 可运行的逻辑参考模型。** 仓库已经包含完整的需求、阶段契约、风险处理与离线验证模型；模型使用合成状态检查门槛逻辑。真实模型服务接入、执行器、权限隔离及项目构建与测试适配器仍待实现。

## 脱敏实践案例与设计模板

新项目可以复制[通用 Agent 设计模板](docs/templates/agent-design.md)，先填写交付物和验收例，再按场景选用构建、离线交接或差异分析。以下案例用合成规则和数据说明设计取舍。仓库可复现的检查范围见[验证说明](docs/verification.md)。

| 案例 | 读者可以从中解决的问题 |
| --- | --- |
| [Java 批处理生成与测试](docs/cases/java-batch.md) | 如何从规则独立算出预期，并用本次构建产物验证批处理输出？ |
| [COBOL 代码生成](docs/cases/cobol-generation.md) | 如何发现字段布局错位，并确定共享 COPY 修改后要重编哪些程序？ |
| [COBOL 离线测试资料生成](docs/cases/cobol-offline-tests.md) | 如何交付可在另一套环境执行的用例、输入与预期文件？ |
| [新旧系统执行结果差异分析](docs/cases/result-differences.md) | 相同的前导零差异，怎样区分数值格式变化与标识被改变？ |

需要制定工程验收步骤时，分别参阅 [Java 整体构建与作业验证](docs/validation/java.md)和 [COBOL 本地检查与目标环境验证](docs/validation/cobol.md)。

直接开发可从[四个项目的 Agent 与逐步提示词索引](examples/README.md)进入。各项目手册附可加载的角色定义、启动指令、工具命令、通过条件和失败后的恢复位置：[Java 十五步](examples/java-batch/AGENT-WORKFLOW.md)、[COBOL 源码生成](examples/cobol-generation/AGENT-WORKFLOW.md)、[COBOL 离线测试](examples/cobol-offline-tests/AGENT-WORKFLOW.md)、[差异分析与指定行重做](examples/result-differences/AGENT-WORKFLOW.md)。每个目录同时保留可运行的合成示例和附件用途对照。

四个项目各有一份[从启动提示词到失败恢复的实跑记录](examples/README.md#在新项目里使用)，可以对照正常与故障回执检查自己的工具接入。

## 在 Codex 里直接运行四个 Agent

在 Codex 中打开 `agent-code-test` 仓库根目录，按项目选一段，整段复制到聊天框发送即可。每段都用仓库自带的脱敏数据，并告诉 Codex 去哪里读角色、用哪个启动提示词、怎样验收。已有运行结果时使用新的输出目录，保留上次的日志和产物。

### Java 批处理生成与测试

```text
进入 examples/java-batch。
读取 .github/agents/java-batch.agent.md 和 .github/prompts/run-java-batch.prompt.md，以 java-batch 的身份按 AGENT-WORKFLOW.md 的 01–15 步逐步读取提示词并实际执行。
用 fixtures/amounts.txt 中的 99.99、100.00、100.01 验证费用规则。
运行作业前，从规则独立算出三笔预期，并与 fixtures/expected.txt 核对。
检查 JDK 8 和 Maven，从工程根目录干净地整体编译。
用本次生成的 class 运行 example.FeeBatch，逐行比较实际输出。
保存比较结果后再运行 JUnit 和 JaCoCo。
SpotBugs 列为本例范围外。
交付实际命令、退出码、三笔对照、测试数量和覆盖率报告位置。
遇到失败时保留现场，从手册中最早受影响的步骤恢复。
缺工具的步骤写明待验证。
```

### COBOL 源码生成与编译

```text
进入 examples/cobol-generation。
读取 .github/agents/cobol-builder.agent.md 和 .github/prompts/generate-cobol.prompt.md，以 cobol-builder 的身份按 AGENT-WORKFLOW.md 逐步执行。
以 DEMO.cbl 和 ITEMREC.cpy 为样例，只在本次运行目录生成候选。
按 01–06 核对六字节记录的站点、数量、状态和程序调用路径，对本次候选运行 check_source.py。
列出实际检查范围、返回码和发现。
接着执行 prompts/07-build-handoff.md 的公开构建示例。本机缺 cobc 时，若 Docker 可用，走该步的容器编译和逐字节比较。
若有 cobc，用固定格式和本次 COPY 目录编译候选，向新生成的程序输入 AA001Y，核对输出是否为一行 AA。
COPY 有改动时重编所有受影响的程序。
分别报告静态检查、GnuCOBOL 编译与样例运行、正式目标机验证的结论及证据位置。
缺编译器或目标机回执时，把相应项记为待验证。
```

### COBOL 离线测试资料准备

```text
进入 examples/cobol-offline-tests。
读取 .github/agents/cobol-packet.agent.md 和 .github/prompts/prepare-cobol-tests.prompt.md，以 cobol-packet 的身份按 AGENT-WORKFLOW.md 的 01–07 步执行。
本次只准备交给执行方的测试包。
按设计和 COPY 复核 cases.json 的四条用例，先写下预期，再用 packet.py prepare 在新目录生成包，执行 packet.py check，并独立读回落盘字节。
核对 C-01 输入六字节、预期为 AA 加 LF。
C-02、C-03 的预期文件应存在且为零字节。
C-04 保留为 HELD。
交付包目录、用例确认报告和数据确认报告。
列出 READY、HELD 及原因，写明本次业务执行数为 0，告诉执行方应回传哪些 .rc 和 .out 文件供第 08 步核验。
```

### 新旧结果差异分析（整批）

```text
进入 examples/result-differences。
读取 .github/agents/diff-coordinator.agent.md 和 .github/prompts/analyze-differences.prompt.md，以 diff-coordinator 的身份按 AGENT-WORKFLOW.md 的 01–07 步实际执行。
本次全量比较 old.csv、new.csv、rules.json。
新建批次 artifacts/codex-01（已存在就换新编号），用 python3 compare.py old.csv new.csv rules.json 生成该批的 facts.json，候选写入该批的 reviews/。
请实际使用 Codex 子 Agent 派工。
让子 Agent 读取 .github/agents/diff-row.agent.md 和 prompts/04-investigate.md，分别调查 sample-1 的 quantity 和 site，每项只写所派行的候选。
若当前会话无法委派，按步骤 03 输出可交给独立 Codex 对话的任务并停在待派工。
等候选返回后，用 check_reviews.py 对该批 facts.json 和 reviews/ 做整批校验，报告两项的机械比较类别、原因还缺什么证据、实际派工和校验结果。
最后给出本次批次路径，供单行重跑使用。
```

### 差异分析只重跑一行

先完成上面的整批分析。下面使用首批路径 `artifacts/codex-01`；如果整批输出用了其他编号，把提示词里的批次路径换成实际路径。要重跑另一行，修改记录键、字段和重做原因。

```text
进入 examples/result-differences。
读取 .github/agents/diff-coordinator.agent.md 和 .github/prompts/reanalyze-row.prompt.md，以 diff-coordinator 的身份从 prompts/08-rerun-row.md 开始。
原批次为 artifacts/codex-01，记录键为 sample-1，字段为 site。
只重跑这一行。
上次还无法判断是否由新系统删掉站点前导零，这次请明确需要的两份证据，并给出一个能推翻该推断的观察。
先核对原批 facts.json、reviews/ 和已有意见，保存原批所有候选文件的 SHA-256。
保留原批，在其下新建 revision-01/reviews/（已有则换新修订号）。
实际派一个 Codex 子 Agent，要求它读取 .github/agents/diff-row.agent.md 和 prompts/04-investigate.md，只写新修订中的 site 候选。
若无法委派，返回该行的交接材料并标为待派工。
收到候选后执行 python3 check_reviews.py artifacts/codex-01/facts.json artifacts/codex-01/revision-01/reviews --row sample-1 site，修订号随实际目录替换。
报告退出码、该行结论及证据缺口，复核原批候选摘要，包括 quantity。
确认新修订只有 site 的候选，验收范围写为该行。
```

## 要解决的问题

生成代码不等于完成交付。常见问题包括：代码和测试预期继承同一个需求误读；新代码失败后误用旧产物；提示词限制没有落实为工具权限；修正后复用旧测试结果；恢复任务时重置重试次数。

本项目把这些问题转成具体的输入、证据、权限、状态和验收契约。它面向希望建立可信 AI 编程流程的开发者、测试人员及工程负责人。

## 功能与当前状态

| 能力 | 设计内容 | 当前状态 |
| --- | --- | --- |
| 需求准备 | 固定原始需求版本，关联关键条件、字段映射和来源位置 | 已形成规格 |
| 候选代码生产 | 根据模板、接口和规则生成代码；保留歧义及修正提案 | 已形成规格，生成服务待接入 |
| 工程检查 | 基础规则、真实构建或项目工程检查、静态检查、需求差分分别判断 | 已形成契约，工具适配待实现 |
| 测试准备 | 生成测试资料，关联关键需求与行为断言，避免只核对用例编号 | 已形成规格 |
| 实际验证 | 独立预期、数据与驱动核验、真实执行、失败分析和可选覆盖分析 | 已形成规格，真实项目验收未运行 |
| 执行治理 | 权限边界、修订身份、提交恢复、有限预算、变更失效 | 规格已定义；部分门槛有抽象模型 |
| 逻辑检查 | 正反例、门槛真值表、有界状态迁移 | 可运行，结果可复现 |

“已形成规格”表示要求写清楚，不表示对应运行能力已经实现。参考模型中的角色和证据是抽象输入，不能代替真实权限、构建日志或业务确认。

## 工作流程

```mermaid
flowchart LR
    I[冻结需求 规则 接口与独立预期] --> A[A 需求准备]
    A --> B[B 候选代码生产]
    B --> C[C 工程与语义检查]
    C --> G[工程结论]
    C --> D[D 测试准备与追溯]
    D --> E[E 实际执行与分析]
    E --> P[选定样例的试点结论]
```

工程结论依赖当前代码的工程证据。试点结论还需要需求复核、独立预期和实际样例。缺少运行环境时，可以整理候选资料，把相关检查记为未执行。

## 关键设计

- **模型提供候选，工具和负责人提供依据。** 模型不能自己批准业务预期、修改权威预算或登记真实实绩。
- **版本与证据绑定。** 需求、接口、规则、工具、环境、源码、数据和驱动变化，会使相关旧结果失效。
- **检查能力如实表达。** 缺工具或无法判定不能被写成“通过”或“不适用”。
- **修正有界。** 同一逻辑任务的预算跨阶段、恢复及运行目录累计；重复失败无新依据时停止。
- **生成预期与业务预期分开。** 例如需求为“大于阈值”，生成代码误用“大于等于”时，独立的等于边界样例应发现错误。
- **失败证据保持原样。** 分析任务说明失败原因，修复通过新修订及重新执行产生证据。

## 快速运行逻辑参考模型

运行环境：Python 3.10 或更新版本；只使用标准库，无第三方依赖。

```bash
git clone https://github.com/popyun/agent-code-test.git
cd agent-code-test
python3 -m reference.gate_model
```

保存完整检查结果：

```bash
python3 -m reference.gate_model --output artifacts/gate-checks.json
```

当前基线为46项定向断言、1,024种门槛组合，以及最大深度4、14类事件的18,312次状态迁移检查，涉及6,289个不同状态。基线保存在[验证记录](docs/verification-baseline.json)，方法及局限见[验证说明](docs/verification.md)。这些数字说明抽象逻辑的检查范围，不说明代码生成准确率或业务正确率。

## 如何阅读与使用

1. 从[产品需求](docs/product-requirements.zh-CN.md)确定三类交付及十二项规范。
2. 用[架构与职责](docs/architecture.md)定义输入、执行器、工具和确认人的边界。
3. 参考[提示词契约](docs/prompt-contracts.md)设计任务输入和候选输出。
4. 运行参考模型，理解旧结果、缺证据、预算恢复及独立预期如何影响门槛。
5. 为一个真实项目接入小范围适配器，按验收清单验证，再扩大自动化范围。

## 迭代过程

| 规格版本 | 主要变化 |
| --- | --- |
| 0.1 | 建立需求转换、代码生成、工程检查和测试准备的阶段结构 |
| 2.0 | 按五个工作包组织流程，加入证据身份、执行治理和独立业务验证 |
| 2.1 | 收敛重复规范，调整实施依赖，把独立样例与原件核验前置 |
| 2.2 | 修复十类风险，明确权限、状态、提交恢复、复用依赖和三类交付；完成有限逻辑检查 |

仓库以2.2规格作为首次公开基线。上述版本记录的是方案迭代，完整变更理由见[CHANGELOG](CHANGELOG.md)，不是对历史运行版本的发布承诺。

## 下一步

优先实现单项目执行器、不可变输入与产物记录、真实工程检查适配、独立样例及恢复验证；之后才评估测试生成、驱动、调度和覆盖分析的进一步自动化。[路线图](docs/roadmap.md)给出进入下一步所需的证据。

## 贡献与许可

欢迎通过 Issue 提出需求歧义、状态反例或适配器建议。提交内容请使用可公开的最小复现，说明版本、预期、实际结果和证据。贡献说明见[CONTRIBUTING](CONTRIBUTING.md)。

本仓库的公开重写文档与参考代码采用[MIT许可证](LICENSE)。来源与范围见[provenance](docs/provenance.md)。
