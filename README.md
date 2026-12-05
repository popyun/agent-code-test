# Agent Code & Test

[English](README.en.md) · [项目短稿 / Project brief](docs/project-brief.md) · [产品需求](docs/product-requirements.zh-CN.md) · [架构](docs/architecture.md)

**四套可在 Codex 中运行的 Agent 工作流，用于 Java 与 COBOL 批处理开发、离线测试交接和新旧系统输出核对。** 每套都有角色定义、分步提示词、实际工具命令及失败后的恢复位置。公开代码为独立重写版，样例全部使用合成数据。[启动提示词](#在-codex-里直接运行四个-agent) · [通用设计模板](docs/templates/agent-design.md) · [来源说明](docs/provenance.md)

旧系统输出 `007`，新系统输出 `7`，该不该报错？数量按数值比较，站点编号按字符比较，两列的结论不同。差异分析 Agent 据此派出两项调查。只重跑站点时，原批数量候选的 SHA-256 在重跑前后相同。工具负责核对值、字节和文件摘要，模型负责解释还要取哪些证据才能判断原因。[整批派工与单行复验记录](examples/result-differences/RUN-VALIDATION.md)

## 四个 Agent 已验证什么

| 工作流 | 在公开样例上实际观察到的结果 | 证据 |
| --- | --- | --- |
| [Java 批处理](docs/cases/java-batch.md) | 用 JDK 8 和 Maven 整体编译。本次产物处理阈值上下及恰好等于阈值的三笔输入，费用均符合事先独立算出的预期。3 个 JUnit 测试通过，JaCoCo 记录 8/13 行、5/8 分支。 | [十五步实跑与边界错误恢复](examples/java-batch/RUN-VALIDATION.md) |
| [COBOL 源码生成](docs/cases/cobol-generation.md) | 核对六字节记录与 COPY 布局。本机缺少编译器后，使用 Docker 中的 GnuCOBOL 编译本轮候选。输入 `AA001Y`，输出为 `41 41 0a`，与预期逐字节相等。正式目标机仍待回执。 | [静态检查、编译与执行](examples/cobol-generation/RUN-VALIDATION.md) |
| [COBOL 离线测试交接](docs/cases/cobol-offline-tests.md) | 4 条用例中 3 条就绪，1 条因空白状态规则未定而保留。独立读回 6 个物理文件，确认两个预期输出文件存在且为零字节。准备包与执行方回传的实绩分别验收。 | [准备包与回执核验](examples/cobol-offline-tests/RUN-VALIDATION.md) |
| [新旧结果差异分析](docs/cases/result-differences.md) | 两个子 Agent 分别调查数量和站点。在另一次对话中只重跑 `sample-1/site`；新修订只有站点候选，原批两份候选摘要均保持一致。 | [派工记录、三个候选与复核命令](examples/result-differences/RUN-VALIDATION.md) |

### 用 Python 复核一次单行重跑

在仓库根目录打开终端，用 Python 3.10 或更新版本运行。以下命令读取已提交的事实和候选，无需模型账号。

```sh
cd examples/result-differences
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/reviews
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/revision-01/reviews --row sample-1 site
```

第一条校验检查 2 行，第二条检查 1 行，退出码均为 0。删去第二条的 `--row sample-1 site` 再运行，工具会返回 1，并指出缺少 `quantity`。想让模型重新调查，可从下面的 Codex 提示词开始。迁移到自己的项目时，按语言选用 [Java 整体构建与作业验证](docs/validation/java.md)或 [COBOL 构建与执行交接](docs/validation/cobol.md)。[四套执行手册](examples/README.md)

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

## 实现范围与下一步

公开样例可在 Codex 中调用 Maven、JUnit、JaCoCo、GnuCOBOL 和 Python 检查器。GitHub Actions 另行运行 [Java 与 COBOL 样例](.github/workflows/examples.yml)以及[文档与逻辑模型检查](.github/workflows/verify.yml)。规格 2.2 定义了生产执行器、权限隔离和持久化恢复的要求；这些通用组件仍在设计阶段。当前可运行的参考模型用合成状态检查证据失效、预算和恢复规则。[架构](docs/architecture.md) · [验证范围](docs/verification.md)

**计划中的 Grok API 实验**将从两列差异入手。给 Grok 与现有 Codex 基线相同的合成输入、字段规则和工具接口，检查它能否正确选择调查范围、识别缺失证据并只重跑指定行。记录工具参数、校验退出码、重试次数和 token 用量。Grok 实验尚待执行。[双语项目短稿与评测计划](docs/project-brief.md)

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

## 生产执行器路线图

生产化的下一步是把单项目执行器接入真实工程，为输入、构建产物和恢复记录保留可核验的版本，再用独立用例验收。[路线图](docs/roadmap.md)

## 贡献与许可

欢迎通过 Issue 提出需求歧义、状态反例或适配器建议。提交内容请使用可公开的最小复现，说明版本、预期、实际结果和证据。贡献说明见[CONTRIBUTING](CONTRIBUTING.md)。

本仓库的公开重写文档与参考代码采用[MIT许可证](LICENSE)。来源与范围见[provenance](docs/provenance.md)。
