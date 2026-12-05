# Agent Code & Test

[English](README.en.md) · [项目短稿 / Project brief](docs/project-brief.md) · [产品需求](docs/product-requirements.zh-CN.md) · [架构](docs/architecture.md)

**四套可在 Codex 中运行的 Agent 工作流，用于 Java 与 COBOL 批处理开发、离线测试交接和新旧系统输出核对。** 每套都有角色定义、分步提示词、实际工具命令及失败后的恢复位置。公开代码为独立重写版，样例全部使用合成数据。[启动提示词](#在-codex-里直接运行四个-agent) · [通用设计模板](docs/templates/agent-design.md) · [来源说明](docs/provenance.md)

同样是 `007 → 7`，数量按数值比较，结果相等。站点编号按字符比较，结果不同。要判断前导零在哪一步消失，还需要同一记录的入站原文和从解析到导出的处理记录。当前证据只能确定两侧输出有差异。[差异分析实跑记录](examples/result-differences/RUN-VALIDATION.md)

## 已完成的 Codex 实跑

| 工作流 | 在公开样例上实际观察到的结果 | 证据 |
| --- | --- | --- |
| [Java 批处理](docs/cases/java-batch.md) | 故障注入把收费条件从“达到阈值”改成“超过阈值”。JDK 8 下 Maven 整体编译和作业执行均成功，但金额 `100.00` 实收 `0.00`，独立预期为 `2.00`，逐行比较返回 1。修正后重新编译，三笔费用均匹配，3 个 JUnit 测试通过。 | [边界错误与恢复](examples/java-batch/RUN-VALIDATION.md#在哪里失败从哪里恢复) |
| [COBOL 源码生成](docs/cases/cobol-generation.md) | 核对六字节记录与 COPY 布局。本机缺少编译器后，使用 Docker 中的 GnuCOBOL 编译本轮候选。输入 `AA001Y`，输出为 `41 41 0a`，与预期逐字节相等。正式目标机仍待回执。 | [静态检查、编译与执行](examples/cobol-generation/RUN-VALIDATION.md) |
| [COBOL 离线测试交接](docs/cases/cobol-offline-tests.md) | 4 条用例中 3 条就绪，1 条因空白状态规则未定而保留。独立读回 6 个物理文件，确认两个预期输出文件存在且为零字节。准备包与执行方回传的实绩分别验收。 | [准备包与回执核验](examples/cobol-offline-tests/RUN-VALIDATION.md) |
| [新旧结果差异分析](docs/cases/result-differences.md) | 两个子 Agent 分别调查数量和站点。随后按记录键和字段定向重查 `sample-1/site`，新修订只有站点候选。独立比对重查前后的 SHA-256，原批事实文件、数量候选和站点候选的内容均保持原样。 | [派工、候选与 SHA-256 对照](examples/result-differences/RUN-VALIDATION.md#从-readme-复制到两个新-codex-对话) |

### 用 Python 复核整批与按记录键和字段定向重查的结果

在仓库根目录打开终端，用 Python 3.10 或更新版本运行。以下命令读取已提交的事实和候选，无需模型账号。

```sh
cd examples/result-differences
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/reviews
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/revision-01/reviews --row sample-1 site
```

整批校验检查 2 项，按记录键和字段定向重查的校验检查 1 项，两次均返回 0。去掉第二条命令末尾的 `--row sample-1 site`，校验器会要求完整批次，返回 1 并指出 `quantity: missing review`。校验通过说明所选候选的结构和调查接收方符合规则，差异原因仍待取证。原批文件是否保持原样，由实跑中独立计算的前后 SHA-256 逐文件比对确认。[查看摘要与取证要求](examples/result-differences/RUN-VALIDATION.md#从-readme-复制到两个新-codex-对话)

## 在 Codex 里直接运行四个 Agent

在 Codex 中打开仓库根目录，从对应示例页复制完整提示词。差异分析先跑整批，再沿用同一批次的事实文件。

- <a name="java-批处理生成与测试"></a>[Java 批处理生成与测试](examples/java-batch/README.md#codex-启动提示词)
- <a name="cobol-源码生成与编译"></a>[COBOL 源码生成与编译](examples/cobol-generation/README.md#codex-启动提示词)
- <a name="cobol-离线测试资料准备"></a>[COBOL 离线测试资料准备](examples/cobol-offline-tests/README.md#codex-启动提示词)
- <a name="新旧结果差异分析整批"></a>[差异分析 · 整批调查](examples/result-differences/README.md#整批调查启动提示词)
- <a name="差异分析只重跑一行"></a>[差异分析 · 按记录键和字段定向重查](examples/result-differences/README.md#按记录键和字段定向重查)

[四套执行手册](examples/README.md) · [Java 整体构建与作业验证](docs/validation/java.md) · [COBOL 构建与执行交接](docs/validation/cobol.md)

## 要解决的问题

生成代码不等于完成交付。常见问题包括：代码和测试预期继承同一个需求误读；新代码失败后误用旧产物；提示词限制没有落实为工具权限；修正后复用旧测试结果；恢复任务时重置重试次数。

本项目把这些问题转成具体的输入、证据、权限、状态和验收契约。它面向希望建立可信 AI 编程流程的开发者、测试人员及工程负责人。

## 实现范围

公开样例可在 Codex 中调用 Maven、JUnit、JaCoCo、GnuCOBOL 和 Python 检查器。GitHub Actions 另行运行 [Java 与 COBOL 样例](.github/workflows/examples.yml)以及[文档与逻辑模型检查](.github/workflows/verify.yml)。规格 2.2 定义了生产执行器、权限隔离和持久化恢复的要求；这些通用组件仍在设计阶段。当前可运行的参考模型用合成状态检查证据失效、预算和恢复规则。[架构](docs/architecture.md) · [验证范围](docs/verification.md)

## Grok API 拟议评测

这项评测尚未执行。拟沿用 Codex 实跑中的合成输入、字段规则和校验器，让 Grok 先调查两个字段，再按记录键和字段定向重查 `sample-1/site`。计划记录工具参数、校验退出码、缺失证据、重试次数和 token 用量，并独立比对原批文件在重查前后的 SHA-256。[双语评测计划](docs/project-brief.md)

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
- **独立预期先于执行。** 依据收费规则先确定三笔边界金额的预期，再与本次构建的作业输出逐笔比较。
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
