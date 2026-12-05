# 四个 Agent 项目的开发参考

每个目录包含一份独立重写的最小实现、合成样例和一张附件用途对照表。表中编号与私有原件清单一致。项目专用工具、业务表格和第三方实现只登记用途。

| 项目 | 开发入口 | 原附件对照 |
| --- | --- | --- |
| Java 批处理 | [Maven、JUnit 与比较结果](java-batch/README.md) | [46 份](java-batch/materials.md) |
| COBOL 代码生成 | [固定格式主程序、COPY 与静态检查](cobol-generation/README.md) | [16 份](cobol-generation/materials.md) |
| COBOL 离线测试 | [测试包准备、外部执行与回执校验](cobol-offline-tests/README.md) | [29 份](cobol-offline-tests/materials.md) |
| 新旧结果差异分析 | [比较键、字段规则与逐行调查记录](result-differences/README.md) | [24 份](result-differences/materials.md) |

在仓库根目录运行 `python3 examples/test_examples.py`，可用合成回执检查静态工具的返回码、测试包的成功与失败条件以及前导零差异。完整示例工作流还会用 Java 8 运行 Maven 与 JUnit，用 GnuCOBOL 构建合成主程序，再将它的真实输出交给测试包验证。原工程的专用目标机需要单独验收。
