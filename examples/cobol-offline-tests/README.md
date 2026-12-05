# 离线测试包开发参考

`cases.json` 独立记录输入、预期和依据。公开例子包含三个 READY 用例及一个 HELD 用例。离线准备程序生成物理输入和预期文件，读回确认字节并保存摘要。在本目录运行：

```sh
python3 packet.py prepare packet-v1
python3 packet.py check packet-v1
```

交接前的 `check` 核对当前用例定义、清单及落盘字节，发现混入其他用例或 HELD 用例的测试文件会返回 2。再按设计独立读回字段和预期。每个 READY 用例的 `.in` 恰好六字节，不含记录分隔符。这个示例约定输出为 ASCII 字节，输出站点时以 LF 结束，零条时仍要存在一个空输出文件。对接真实执行环境时按正式文件协议调整，将该运行和构建版本记入交接记录。

执行人员为每个 READY 编号回传 `编号.rc`（十进制业务返回码）和 `编号.out`（实际输出字节），放在同一个结果目录。以下命令检查资料是否仍属当前版本，并比较回传结果：

```sh
python3 packet.py verify packet-v1 returned-results
```

程序用 0 表示已执行用例全部匹配，1 表示业务返回码或输出不符，2 表示资料或回执不完整等控制故障。HELD 显示为 NOT_RUN。公开例子覆盖文件和返回码；接入业务系统后另需按原型约定验证日志基准、负例及预期故障证据。

[加载 Agent、逐步提示词与验收条件](AGENT-WORKFLOW.md) · [原案例](../../docs/cases/cobol-offline-tests.md) · [COBOL 交接链路](../../docs/validation/cobol.md) · [附件用途与公开对应物](materials.md) · [启动、故障与恢复实跑记录](RUN-VALIDATION.md)

## Codex 启动提示词

在 Codex 中打开 `agent-code-test` 仓库根目录，将下面整段粘贴到新对话。每次运行选用新的输出目录。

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
