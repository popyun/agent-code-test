# 04　整体编译交付单元

检查测试源码目录，即使只有测试辅助类也应编译它。先核对本次产物，再交给静态分析。

**输入**　本次候选源码、依赖和第 01 步环境记录。

**工具与操作**　在工程根目录执行 `mvn -B test-compile -DskipTests`；仅生产源码的交付单元可使用 `mvn -B compile`。如不能确认是否混有旧 class，在干净工作副本运行 `mvn -B clean test-compile -DskipTests`。核实 `target/classes/example/FeeBatch.class` 及 `target/test-classes/example/FeeBatchTest.class` 属于本次构建。

**交付**　保存返回码、构建日志、目标类名和产物位置。

**通过条件**　Maven 成功且本次构建确实包含目标类及必要的测试类。本步通过只表示编译成功。

**失败或资料不足**　保留原日志，区分环境、依赖和源码错误。修正后从工程入口重编，旧 class 不参与后续运行。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（J05、J17、J20）
