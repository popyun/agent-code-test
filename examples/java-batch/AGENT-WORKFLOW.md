# Java 批处理 Agent 执行手册

这是单 Agent 的十五步作业。原件中 J01 调度 J02–J16；公开流程保持同序，每步都给出输入、操作、产物、通过条件和恢复点。

[Agent 定义](.github/agents/java-batch.agent.md) · [任务启动提示词](.github/prompts/run-java-batch.prompt.md) · [可运行示例](README.md) · [附件编号对照](materials.md)

## 开始一次任务

用 VS Code 打开**本项目目录**作为工作区，选择 `java-batch` 并运行 `/run-java-batch`。在其他客户端也可加载角色正文，再发送启动提示词并填入任务参数。可以从这条任务开始：

> 以本项目 fixtures 和 README 中的三笔金额为输入，从第 01 步运行公开 Maven、作业比较和 JaCoCo 范围。正式 SpotBugs 单列待接入。

第一次可选公开样例范围：JDK 8、Maven、合成作业与 JaCoCo。第 05 步在此范围登记为‘范围外（无静态插件）’。正式任务如果要求 SpotBugs 而插件不可用，停在 05 并标为待验证。需要专用二进制数据工具、作业框架、工作簿或覆盖率转换器的工程，在对应步骤提供适配器。

下文命令均从本项目目录执行。示例以 `artifacts/demo-01` 为本次交付目录，先执行 `mkdir -p artifacts` 和 `mkdir artifacts/demo-01`。如果第二条提示目录已存在，请选择新的编号并同步替换命令中的目录，恢复任务则核对原运行记录后使用原目录。

## 逐步提示词

| 指令 | 对照编号 |
| --- | --- |
| [01　确认工作区和执行环境](prompts/01-prepare.md) | J01、J02、J17–J20、J43 |
| [02　从设计生成候选作业](prompts/02-generate.md) | J03 |
| [03　按工程约定检查源码](prompts/03-review-style.md) | J04 |
| [04　整体编译交付单元](prompts/04-build.md) | J05、J17、J20 |
| [05　分析本次构建的类](prompts/05-static-analysis.md) | J06、J22 |
| [06　设计可判定的业务用例](prompts/06-specify-tests.md) | J07、J35–J37 |
| [07　复核用例与设计的对应关系](prompts/07-review-tests.md) | J08 |
| [08　按用例生成物理输入](prompts/08-build-inputs.md) | J09、J19、J33、J34、J38、J41、J42 |
| [09　从保存的输入读回条件](prompts/09-readback.md) | J10 |
| [10　独立推导并固定预期](prompts/10-independent-expected.md) | J11、J40 |
| [11　执行本次构建的批处理](prompts/11-run-job.md) | J12、J29 |
| [12　逐项比较实际与预期](prompts/12-compare.md) | J13、J39 |
| [13　准备覆盖率测量](prompts/13-prepare-coverage.md) | J14、J21、J23、J24 |
| [14　运行 JUnit 与覆盖率工具](prompts/14-integrated-tests.md) | J15、J26、J32 |
| [15　解释未走到的分支并交付](prompts/15-interpret-coverage.md) | J16、J25、J27 |

## 工具和判定

| 步骤 | 实际入口 | 核验材料 |
| --- | --- | --- |
| 01、04 | `mvn -version`，`mvn -B test-compile -DskipTests` | Maven 所用 JDK、本次构建日志、目标生产类和测试类。测试编译不会执行 JUnit。 |
| 05 | 项目集成的 SpotBugs 命令，见分步提示词 | 核验扫描对象、排除项、报告和发现处置。公开 POM 未配置该插件。 |
| 06–10 | 设计复核、输入读回、独立预期 | 99.99、100.00、100.01 三个输入分别预期 0.00、2.00、2.00。 |
| 11–12 | `java -cp target/classes example.FeeBatch` 加第 08 步登记的输入路径、`diff -u` | 第 09 步读回与第 11 步执行共用 `input.path`。将本次 stdout 写到 `artifacts/demo-01/actual.txt`，stderr 与退出状态另存。diff 返回 0 相同、1 不同、>1 为工具错误。 |
| 13–15 | `mvn -B clean verify -Pcoverage` | 读 Surefire 实际测试数及失败数、JaCoCo 报告与源码；对未覆盖的条件逐项说明。 |

若 J-02 的实际费用为 0.00，保存实际输出、独立预期 2.00、输入和构建日志，回到条件生成处修复并整体重编。JUnit 或覆盖率成功都不能冲销这条差异。

## 运行记录与恢复

每步交接保留以下字段。工具未运行时写明缺什么，业务判断注明条款和实际观察。运行前已经明确排除的可选项写为范围外，并保留范围依据。

| 对象及修订 | 当前步骤与输入版本 | 调用或复核操作 | 返回码及产物位置 | 断言与结论 | 失败证据、累计重试及恢复位置 |
| --- | --- | --- | --- | --- | --- |
| 填程序或行键 | 填设计、规则、源码或包版本 | 填实际命令或所核对条款 | 记录本次文件与日志 | 通过／失败／待验证／范围外 | 从最早失效的一步接续 |

迁移新项目时保留本目录的 `.github/`、`prompts/` 和本手册，将合成规则、输入位置、工具入口、导出格式及通过条件换成本项目约定。
