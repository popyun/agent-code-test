# COBOL 离线测试 Agent 实跑记录

## 从 README 复制到新 Codex 对话

2026-12-05，在 `586a610` 的干净副本上验证。新对话先确认仓库根目录，随后原样收到 [README 的离线测试提示词](../../README.md#cobol-离线测试资料准备)。本轮约定只做 01–07，业务程序实际执行数为 **0**。

| 核对项 | 本轮实绩 |
| --- | --- |
| 运行与交付 | 先写用例确认报告并冻结预期，再运行 `packet.py prepare` 和 `packet.py check`，两者均返回 0。交付用例确认报告、数据确认报告和资料包。 |
| 独立读回 | 3 条 READY 各有一个六字节输入和一个预期文件。C-01 预期为 `41 41 0a`；C-02、C-03 的预期文件均存在且为零字节。C-04 因空白状态处置未定列为 HELD，包内没有其数据文件。 |
| 接收方复核 | 从落盘包再次执行 `python3 packet.py check artifacts/handoff-20261205-01/packet`，读到 6 个数据文件、1 个 HELD，返回 0。清单 SHA-256 为 `5e174f046f4acd2514a93a7d40df694a45e411f00ed91d8a195e9f4072358949`。第 08 步等待执行方回传 3 组 `.rc` 和 `.out`。 |

## VS Code 原生斜杠命令验证

2026-12-05，VS Code 1.136.1（macOS arm64），内置 GitHub Copilot 0.64.1。以 `7625f60` 的合成项目副本为工作区，只信任该副本。核对了聊天面板的角色、该轮会话保存的 `promptFile` 引用与角色正文。

以项目目录为独立工作区，从 `/` 补全选中 `/prepare-cobol-tests`，界面显示从设计准备测试资料、复读文件和检查回执的说明。提交后角色切换为 `cobol-packet`。会话以 [prepare-cobol-tests.prompt.md](.github/prompts/prepare-cobol-tests.prompt.md) 为根提示文件，角色正文与[定义文件](.github/agents/cobol-packet.agent.md)一致。

该轮显示需要登录 GitHub Copilot，工具调用为 0。此次 IDE 会话尚未生成测试包，也没有执行或核验回执。

## Codex 工具实跑

2026-12-05，在 `d19607d` 的合成项目副本中，Codex 手动加载[启动提示词](.github/prompts/prepare-cobol-tests.prompt.md)指定的 [cobol-packet](.github/agents/cobol-packet.agent.md)，按[八步手册](AGENT-WORKFLOW.md)逐步调用工具。首次输入要求核对四条用例、生成包及两份报告。第 07 步完成时业务程序执行数仍为 0。后续另以已构建程序验证第 08 步。

| 步骤 | 本次实际操作 | 观察与判断 |
| --- | --- | --- |
| 01 推导预期 | 读取合成规则、ITEMREC.cpy、文件协议和 cases.json | 从两个条件“启用、数量至少为一”推得 1 条站点输出和 2 条零输出。空白状态缺依据。 |
| 02 检查输入 | 按 2／3／1 字节展开四条记录，逐项改变数量或状态 | C-01 恰好为 1，C-02 仅降低数量，C-03 仅取消启用；三个条件都可由输入直接安排。 |
| 03 确认断言 | 在运行前写下业务返回码、输出文件存在性及逐字节预期 | C-01 预期 AA 加 LF；C-02、03 均须存在长度为 0 的文件。缺文件属于回执缺失。 |
| 04 划分范围 | 固定 READY／HELD 编号和恢复原因 | 4 条中 C-01～03 可运行，C-04 待确认空白规则。见[用例确认报告](validation/case-review.md)。 |
| 05 准备包 | `python3 packet.py prepare artifacts/validation/packet` | 返回 0；生成 3 份输入、3 份预期及清单，C-04 无物理文件。 |
| 06 独立读回 | 用 Python 单独打开保存的文件，按 COPY 切片、计算 SHA-256，与步骤 01 冻结的值比较 | 三份输入均为六字节；C-01 的预期为十六进制 41 41 0a；所有数据及清单摘要一致。见[数据确认报告](validation/data-review.md)。 |
| 07 交付资料 | 将两份报告分别落盘并读回，清点 4 条用例与 3 组物理资料 | 公开文本和数据包交付通过。本批未接入原型合册工作簿、目标环境日志断言及正式目标机。 |
| 08 执行与验收 | 核对 GnuCOBOL 3.1.2.0 构建产物摘要，在 Linux 容器中用 `run_demo.py` 启动三个 READY 用例；在接收侧用 `packet.py verify` 独立核对实际回执 | 首次执行返回 0。C-01 进程返回 0，输出 `41 41 0a`；C-02、C-03 进程均返回 0，输出文件均存在且为零字节。三份 stderr 为空。C-04 无任何回执，显示 NOT_RUN。 |

## 故障定位和恢复

**传输漏掉零字节文件。** 用第 08 步真实执行得到的九份回执制作交接副本，故意漏传 C-02.out；保留原始运行目录 `actual-01`。在接收侧运行 `python3 packet.py verify artifacts/validation/packet-r2 artifacts/validation/received-partial`，返回 2，定位到缺失的 C-02.out。该用例的进程返回码虽为 0，仍欠输出文件存在的证据。核准程序和包版本均未变化后，只从 08 用同一产物重跑到新目录 `actual-02`，驱动和接收校验均返回 0。新旧两次真实运行的九份回执逐字节一致，保留缺件交接副本。产物的 SHA-256 为 `9c6ff899f6e8531c2c7c537f1aca52437655196639d1c21349b9a50b20ed022b`，包清单为下文的 `5e174f04…`。

从本项目目录复跑时，将准备好的测试包放在下方位置，并将环境变量 `DEMO_EXE` 指向本系统可运行的 [COBOL 生成样例](../cobol-generation/RUN-VALIDATION.md)产物。首次执行和重试各用新的结果目录。

```sh
python3 packet.py check artifacts/validation/packet-r2
python3 run_demo.py "$DEMO_EXE" artifacts/validation/packet-r2 artifacts/validation/actual-02
python3 packet.py verify artifacts/validation/packet-r2 artifacts/validation/actual-02
```

**损坏的包已经触发程序。** 在旁路副本将 C-01.in 从 `AA001Y` 改为 `AA999X`，保留原清单。以只返回成功的进程探针检测启动次数。修复前驱动最终返回 2，却已产生三个业务进程回执。修复后同一坏包在启动前返回 2，诊断为 `Packet changed after preparation`，没有创建结果目录。随后从 05 将原用例重新生成到新目录，在 06 独立复核六个文件，在 07 重读两份报告。恢复包清单 SHA-256 为 `5e174f046f4acd2514a93a7d40df694a45e411f00ed91d8a195e9f4072358949`，与首次合格包一致。损坏副本单独保留。

**包内混入 HELD 的输入。** 在包中额外放入 C-04.in，内容为六字节 `AA001 `。旧校验器只检查登记过的字节，仍然返回 0。修复后，在 06 运行 `python3 packet.py check artifacts/validation/packet-extra` 返回 2 并标出 C-04.in；执行驱动收到这个包也会在启动前返回 2。换用从 05 新生成并独立读回的包，06 返回 0，显示 6 个数据文件、1 个 HELD。

**HELD 有回执仍显示未运行。** 在全套 READY 匹配的控制样本中加入 C-04 的返回码及输出。原校验器返回 0 并报告 `C-04 NOT_RUN`。修复后同一输入返回 2，指出 `C-04.out: receipt outside this packet's READY cases`。保留混入回执的目录，仅从 08 重新接收正确范围的回执。进程探针和构造回执只用于复现控制错误。

可运行 `python3 test_execution_gates.py -v` 重验三条回归。输入字节与回执归属的检查分别在[执行驱动](run_demo.py)和[资料核验入口](packet.py)中。
