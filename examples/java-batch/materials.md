# Java 批处理附件对照

原会话中有 58 条附件记录，按附件标识去重后为 46 份。下表的编号与本机私藏清单一致。公开对应物为重新编写的示例或流程说明；表内注明各自覆盖的范围。

| 编号 | 原附件用途（通用名称） | 公开版对应内容 |
| --- | --- | --- |
| J01 | 主 Agent 顺序与恢复 | [可加载的角色](.github/agents/java-batch.agent.md) · [原型步骤](../../docs/cases/java-batch.md) |
| J02 | 初始化工作区 | [01　确认工作区和执行环境](prompts/01-prepare.md) · [原型步骤](../../docs/cases/java-batch.md) |
| J03 | 从设计生成 Java | [02　从设计生成候选作业](prompts/02-generate.md) · [合成作业](src/main/java/example/FeeBatch.java) |
| J04 | 编码规范复核 | [03　按工程约定检查源码](prompts/03-review-style.md) · [原型步骤](../../docs/cases/java-batch.md) |
| J05 | Maven 编译确认 | [04　整体编译交付单元](prompts/04-build.md) · [编译约定](../../docs/validation/java.md) |
| J06 | SpotBugs 静态分析 | [05　分析本次构建的类](prompts/05-static-analysis.md) · [编译约定](../../docs/validation/java.md) |
| J07 | 生成测试规格 | [06　设计可判定的业务用例](prompts/06-specify-tests.md) · [原型步骤](../../docs/cases/java-batch.md) |
| J08 | 确认测试覆盖条件 | [07　复核用例与设计的对应关系](prompts/07-review-tests.md) · [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J09 | 生成物理输入 | [08　按用例生成物理输入](prompts/08-build-inputs.md) · [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J10 | 读回输入并检查 | [09　从保存的输入读回条件](prompts/09-readback.md) · [原型步骤](../../docs/cases/java-batch.md) |
| J11 | 从设计独立生成预期 | [10　独立推导并固定预期](prompts/10-independent-expected.md) · [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J12 | 执行批处理 | [11　执行本次构建的批处理](prompts/11-run-job.md) · [合成作业](src/main/java/example/FeeBatch.java) |
| J13 | 比较 Expected 和 Actual | [12　逐项比较实际与预期](prompts/12-compare.md) · [开发示例与比较命令](README.md) |
| J14 | 生成覆盖率测量用源码 | [13　准备覆盖率测量](prompts/13-prepare-coverage.md) · [公开覆盖率方案](README.md)，原专用工具仅登记 |
| J15 | 集成 JUnit | [14　运行 JUnit 与覆盖率工具](prompts/14-integrated-tests.md) · [合成 JUnit 用例](src/test/java/example/FeeBatchTest.java) |
| J16 | 回读覆盖率并分析未到达分支 | [15　解释未走到的分支并交付](prompts/15-interpret-coverage.md) · [公开覆盖率方案](README.md)，原专用工具仅登记 |
| J17 | 编辑器任务入口 | [编译约定](../../docs/validation/java.md) |
| J18 | 编辑器运行环境和编码设置 | [编译约定](../../docs/validation/java.md) |
| J19 | 专用数据工具 Java 启动器 | 接入点登记，需由项目提供授权工具和环境配置 |
| J20 | 工程构建描述 | [独立编写的 Maven 配置](pom.xml) |
| J21 | 覆盖率输入文件列表模板 | [公开覆盖率方案](README.md)，原专用工具仅登记 |
| J22 | SpotBugs 排除配置 | [编译约定](../../docs/validation/java.md) |
| J23 | 调用覆盖率工具的批处理 | [公开覆盖率方案](README.md)，原专用工具仅登记 |
| J24 | 覆盖率源码转换脚本 | [公开覆盖率方案](README.md)，原专用工具仅登记 |
| J25 | 测试规格表格导出脚本 | 本机原件保留，公开版仅登记用途 |
| J26 | 覆盖率报告调度脚本 | [公开覆盖率方案](README.md)，原专用工具仅登记 |
| J27 | 工程工具使用说明 | [开发示例与比较命令](README.md) |
| J28 | 同步本机环境路径脚本 | 接入点登记，需由项目提供授权工具和环境配置 |
| J29 | 作业框架运行配置 | 接入点登记，需由项目提供授权工具和环境配置 |
| J30 | 供应商日期配置 | 第三方权利声明随本机原件保留，公开版仅登记用途 |
| J31 | 业务消息目录 | 本机原件保留，公开版仅登记用途 |
| J32 | 供应商覆盖率导出批处理 | 第三方权利声明随本机原件保留，公开版仅登记用途 |
| J33 | 字段清单工具说明 | 接入点登记，需由项目提供授权工具和环境配置 |
| J34 | 数据生成器输入格式说明 | 接入点登记，需由项目提供授权工具和环境配置 |
| J35 | 测试覆盖记录表模板 | [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J36 | 测试用例工作簿 | [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J37 | 单元测试观点目录 | [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J38 | 专用数据生成器入口类 | 接入点登记，需由项目提供授权工具和环境配置 |
| J39 | 按用例比较实际与预期的 Java 类 | [开发示例与比较命令](README.md) |
| J40 | 独立预期构造辅助类 | [预期样例](fixtures/expected.txt)及[边界测试](src/test/java/example/FeeBatchTest.java) |
| J41 | 字段读取辅助类 | 接入点登记，需由项目提供授权工具和环境配置 |
| J42 | 物理数据生成器的 CSV 写出辅助类 | 接入点登记，需由项目提供授权工具和环境配置 |
| J43 | 仓库目录与依赖索引 | [开发示例与比较命令](README.md) |
| J44 | 试行作业工作簿（含截图） | 本机原件保留，公开版仅登记用途 |
| J45 | 目录与提示词工作簿 | [项目执行手册](AGENT-WORKFLOW.md) · [原型步骤](../../docs/cases/java-batch.md) |
| J46 | 开发环境安装手册（含截图） | 本机原件保留，公开版仅登记用途 |
