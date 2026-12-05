# Java 批处理开发参考

这个独立重写的小工程把 UTF-8 文件中的每行金额映射为一行费用。公开规则为“非负金额达到 100.00 收 2.00，否则收 0.00”。三条边界预期独立保存在 `fixtures/expected.txt`，测试和程序可以分别修改、审查和执行。

在本目录使用 JDK 8 和 Maven。先运行 `mvn -version` 核对 JDK，再分别执行：

```sh
mvn -B test-compile -DskipTests
mvn -B test
java -cp target/classes example.FeeBatch fixtures/amounts.txt > target/actual.txt
diff -u fixtures/expected.txt target/actual.txt
mvn -B clean verify -Pcoverage
```

该示例的覆盖率 profile 使用公开的 JaCoCo 插件，通过 verify 阶段生成报告。原型使用专用的测量源码转换与报告工具，两者的输入和结果文件不能混用。公开 POM 提供可移植的起点，原型的 SpotBugs 分析、二进制数据转换及外部作业框架接入见案例说明。

[加载 Agent、逐步提示词与验收条件](AGENT-WORKFLOW.md) · [案例及十五步顺序](../../docs/cases/java-batch.md) · [原型编译与验证](../../docs/validation/java.md) · [附件用途与公开对应物](materials.md)

[查看正常启动、边界失败与恢复的实跑记录](RUN-VALIDATION.md)

## Codex 启动提示词

在 Codex 中打开 `agent-code-test` 仓库根目录，将下面整段粘贴到新对话。每次运行选用新的输出目录。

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
