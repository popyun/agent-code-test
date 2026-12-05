# 08　按需执行已构建程序并验收回执

执行侧只运行 READY。逐例保存业务返回码、实际输出、错误输出，以及要求的故障或日志证据。不要在资料生成步骤内重新编译。

**输入**　已有可执行文件及其构建标识、确认过的测试包、新结果目录、目标环境分配。

**工具与操作**　合成驱动执行 `python3 run_demo.py /path/to/demo artifacts/demo-01/packet artifacts/demo-01/results`。接收现成回执用 `python3 packet.py verify artifacts/demo-01/packet artifacts/demo-01/results`。真实工程另接执行器和日志断言。

**交付**　返回码、每例回执、已跑和未跑的计数。例 C-01 输出 AA 加 LF，C-02/C-03 必须有零字节文件，C-04 为 NOT_RUN。

**通过条件**　判定工具返回 0 且 READY 的运行数、版本和断言均相符；HELD 单列。若要求日志检查还需其自身证据。

**失败或资料不足**　1 表示业务返回码或输出不符；2 为回执缺失、包版本错、文件损坏等控制故障。分别移交业务排查或执行环境修复。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（T03–T09、T11、T22、T25）
