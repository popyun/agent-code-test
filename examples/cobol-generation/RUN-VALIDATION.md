# COBOL 源码生成 Agent 实跑记录

## VS Code 原生斜杠命令验证

2026-12-05，VS Code 1.136.1（macOS arm64），内置 GitHub Copilot 0.64.1。以 `7625f60` 的合成项目副本为工作区，只信任该副本。核对了聊天面板的角色、该轮会话保存的 `promptFile` 引用与角色正文。

以项目目录为独立工作区，输入 `/` 并选中 `/generate-cobol`。聊天框显示源码生成和静态报告的说明，提交后角色切换为 `cobol-builder`。本轮的根提示文件是 [generate-cobol.prompt.md](.github/prompts/generate-cobol.prompt.md)，角色正文与[定义文件](.github/agents/cobol-builder.agent.md)一致。

该轮显示需要登录 GitHub Copilot，工具调用为 0。此次 IDE 会话尚未调用静态检查器或 GnuCOBOL。

## Codex 工具实跑

2026-12-05，从[启动提示词](.github/prompts/generate-cobol.prompt.md)解析出 `cobol-builder`，在 Codex 会话载入[角色](.github/agents/cobol-builder.agent.md)、任务正文与各步提示词。输入基线为 `d19607d` 的公开样例。任务采用公开的 Markdown 审查表范围，复核现成的 DEMO 源码，并在隔离目录验证候选包。下面的退出码来自实际工具调用。

| 步骤 | 工具和实际观察 | 判定 |
| --- | --- | --- |
| 01 确定范围 | 读取 README、源码、已有 COPY，并用 SHA-256 登记版本。DEMO.cbl 摘要前 12 位为 `3eb54e19ba6e`，ITEMREC.cpy 为 `1de4dd488eec`。 | 锁定一个程序、一个成员及本次候选位置。 |
| 02 设计和编辑表 | 写入并重读程序说明与 3 行 CSV。按设计逐项核对站点原值输出、数量下限、状态条件，并反向查回 README 的规则段。 | 三个字段均有源区间、条件、编辑和去向。未给出的异常输入处置留在此次范围外。 |
| 03 布局 | 搜索 COPY 使用者，读磁盘中的 PIC 声明。按 2、3、1 字节切分 `AA007Y`，分别得到 `AA`、`007`、`Y`。 | 六字节完整，唯一使用者为 DEMO。 |
| 04 候选源码 | 读取候选，沿入口追到 ACCEPT、状态及数量的 IF、DISPLAY、STOP RUN；同时比对来源字节。 | 两个条件都成立时才可到达唯一的站点输出。 |
| 05 静态检查 | 对正常候选运行 `python3 check_source.py <候选>/DEMO.cbl <候选>`，返回 0，检查 2 个文件，0 个发现，0 个范围限制。 | 固定格式和简单 COPY 检查通过。 |
| 06 审查交付 | 写出并重读正常与恢复两次的 Markdown 审查表，核对程序、成员及静态状态。 | 已交付公开样例的源码审查；正式审查工作簿和部署方言需接入项目环境。 |
| 07 构建和执行 | 在两个隔离候选目录分别用 GnuCOBOL 3.1.2.0 执行 `cobc -fixed -I . -x -o <新产物> DEMO.cbl`。两次编译均退出 0。每个产物用三个预先落盘的输入和独立预期检验。 | 两轮各 3 项通过，详见下表。 |

## 故障和恢复

第二个候选包只有 DEMO.cbl，刻意漏放 ITEMREC.cpy。项目根目录仍保留完整示例。保留两个命令的首次回执后，Agent 比较了它们实际检查的位置。

| 实际操作 | 退出码 | 能得出的结论 |
| --- | --- | --- |
| 按旧 05 示例在根目录运行 `python3 check_source.py DEMO.cbl .` | 0 | 扫描了根目录的两个文件，对第二个候选包没有证明力。 |
| 把源码和 COPY 目录都指向第二个候选 | 1 | 输出 `DEMO.cbl:5: missing ITEMREC.cpy`，只检查到一个文件，停止交付。 |
| 重读修过的 05，在尚未修复的同一候选上重跑 | 1 | 可稳定捕获同一个缺件。 |
| 回 03 回查布局与来源摘要，将指定成员复制进候选并按字节比对；04 复读调用；05 重跑同一命令 | 0 | 检查两个文件且无发现。恢复次数 1，保留首次失败记录。 |

[03 布局](prompts/03-layout.md)现在登记实际交付成员目录，[05 静态检查](prompts/05-static.md)与[07 构建](prompts/07-build-handoff.md)使用同一次交付的源码和成员。构建命令在候选目录执行，产物进入本轮的新目录。

## 实际程序的输出

输入行尾的 LF 用于驱动 ACCEPT。下表按输出文件的实际字节比较。两次独立构建分别使用初次正常候选和恢复后的候选。

| 输入 | 按设计预先保存的输出 | 正常产物：程序退出码 / cmp | 恢复后新产物：程序退出码 / cmp |
| --- | --- | --- | --- |
| `AA001Y` | `41 41 0a`，一行 AA | 0 / 0 | 0 / 0 |
| `AA000Y` | 空文件，0 字节 | 0 / 0 | 0 / 0 |
| `AA001N` | 空文件，0 字节 | 0 / 0 | 0 / 0 |

交给离线执行方的正常产物 SHA-256 为 `9c6ff899f6e8531c2c7c537f1aca52437655196639d1c21349b9a50b20ed022b`，本轮恢复产物为 `f466e885f7acb269565fae58b4c778528e0bb830ccc573f338f5d53d840e6099`。这两个标识用于定位本次交接。

另外直接执行修订后步骤 07 的命令块。完整候选退出 0，输出和预期一致；在另一个没有 COPY 的候选目录执行同一命令块，编译器在第 5 行报告找不到 ITEMREC，退出 1，新目录中没有可执行文件和实际输出文件。

## 从零复查静态故障

从本项目目录执行下面几条命令。第二次静态检查预期返回 1；补齐成员后的第三次预期为 0。

```sh
trial=$(mktemp -d)
cp DEMO.cbl "$trial/"
python3 check_source.py DEMO.cbl .
python3 check_source.py "$trial/DEMO.cbl" "$trial"
cp ITEMREC.cpy "$trial/"
python3 check_source.py "$trial/DEMO.cbl" "$trial"
```
