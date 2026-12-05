# 差异分析 Agent 实跑记录

## 从 README 复制到两个新 Codex 对话

2026-12-05，在 `586a610` 的干净副本上验证。两个对话各自只先确认仓库根目录。第一个收到 [README 的整批提示词](../../README.md#新旧结果差异分析整批)，第二个在整批验收后收到[单行重跑提示词](../../README.md#差异分析只重跑一行)。直接使用默认批次 `artifacts/codex-01`，两段正文均按原样发送。

| 检查 | 工具与实绩 |
| --- | --- |
| 整批派工 | `compare.py` 读出 sample-1 的两项差异。会话记录有两个独立子 Agent 各自启动和完成的事件，分别调查 quantity 与 site，各交回一份候选。调度端校验整批返回 0，实际检查 2 行。 |
| 只重跑 site | 第二个对话加载 `diff-coordinator`，读取原事实、原候选和重做意见。会话只有一个逐行子 Agent 启动并完成，修订目录中只有 site。用原事实对**新修订目录**执行 `--row sample-1 site` 返回 0，实际检查 1 行。 |
| 校验范围反例 | 在同一新修订目录去掉 `--row`，返回 1 并指出 `quantity: missing review`。回到原批目录，全批仍返回 0。 |

在第二个对话收到任务**之前**，从原批逐文件计算 SHA-256；对话完成后独立重算。下表记录的是文件内容的摘要。候选文件名使用比较器生成的上下文摘要，两种摘要的用途不同。

| 文件 | 重跑前 SHA-256 | 重跑后 |
| --- | --- | --- |
| [原批事实](validation/readme-codex/facts.json) | `adf85a631fcffb629f00da102b4632245682031d1507a1cd5790ba82a82d6acf` | 相同 |
| [原批 quantity](validation/readme-codex/reviews/a64a3f2410aa446086c982465403a130f76f50a536ec0fd7612a39aaa0db706d.json) | `2b19c74ba7b44b33f8dd72aeccb543f3ee65f9b0eab01825974d722d6a04bdb6` | **相同** |
| [原批 site](validation/readme-codex/reviews/d6135a50760995835a21e08f34eebaf38af76b72fd0e567acefcad775f43171e.json) | `83753a06ab8e6a8b55ece8b62a9b4aa8355edb2a4070f710643d3b3cdb0514f5` | 相同 |
| [修订 site](validation/readme-codex/revision-01/reviews/d6135a50760995835a21e08f34eebaf38af76b72fd0e567acefcad775f43171e.json) | 尚未创建 | `1d6dfc36c90d6b20ca2e768bad8454f321e9b9d0477b6a17b88b70dbf55463ab` |

两列均为 `007 → 7`。数量按数值比较为 `format-only`，站点按字符比较为 `value-difference`。新候选列明了要取的两份证据，即同一记录的新侧入站原文和解析至导出的字段处理记录。若入站已为 `7` 且全程保留 `7`，即可推翻“新系统在本次处理删零”。两份证据仍待提供。

从本项目目录可直接复核本次保存的产物。前两条应返回 0，第三条应返回 1 并点名 quantity。

```sh
batch=validation/readme-codex
python3 check_reviews.py "$batch/facts.json" "$batch/reviews"
python3 check_reviews.py "$batch/facts.json" "$batch/revision-01/reviews" --row sample-1 site
python3 check_reviews.py "$batch/facts.json" "$batch/revision-01/reviews"
```

## VS Code 原生斜杠命令验证

2026-12-05，VS Code 1.136.1（macOS arm64），内置 GitHub Copilot 0.64.1。以 `7625f60` 的合成项目副本为工作区，只信任该副本。核对了聊天面板的角色、该轮会话保存的 `promptFile` 引用与角色正文。

在同一项目工作区，从 `/` 补全分别提交了两个入口。`/analyze-differences` 的根提示文件为[整批启动提示](.github/prompts/analyze-differences.prompt.md)，`/reanalyze-row` 的根提示文件为[单行重做提示](.github/prompts/reanalyze-row.prompt.md)。两轮都显示 `diff-coordinator`，角色正文均与[调度定义](.github/agents/diff-coordinator.agent.md)一致；两轮记录中的 `allowedSubagents` 都是 `["diff-row"]`。

两轮都提示登录 GitHub Copilot，工具调用均为 0。当前可确认调度角色有权委派给 `diff-row`。实际派工、行候选生成、指定键复验和非目标行保持原样，均待已登录的 IDE 会话验证。

## Codex 工具实跑

2026-12-05，从基线 `d19607d` 的[整批启动提示词](.github/prompts/analyze-differences.prompt.md)加载 `diff-coordinator`，以 Codex 执行调度。在另一个模型会话按 `diff-row` 的定义派发行材料。逐行角色只写了被指派的候选文件，比较、校验和最终核对由调度角色完成。

| 步骤 | 实际操作与判定 |
| --- | --- |
| 01 登记 | 输入为仓库的 old.csv、new.csv、rules.json。两侧各有一条同键记录，选择新批次、全部字段，不复用旧调查。 |
| 02 比较 | `python3 compare.py old.csv new.csv rules.json` 返回 0，输出两个差异。数量按数值比较为 format-only；站点按字符比较为 value-difference。保存的事实文件 SHA-256 前 12 位为 `adf85a631fcf`。 |
| 03 派工 | 对 sample-1 的 quantity、site 分别准备包含原值、规则、复合键及摘要的任务，交给同一逐行角色。未提供新侧拆分设计或执行日志。 |
| 04 逐行调查 | 逐行角色各写八项对照、一个原因候选与可推翻它的检查。数量数值相等；站点字符不同。两侧输出无法确定哪侧更改了站点值。原始候选见[数量](validation/full/a64a3f2410aa446086c982465403a130f76f50a536ec0fd7612a39aaa0db706d.json)和[站点](validation/full/d6135a50760995835a21e08f34eebaf38af76b72fd0e567acefcad775f43171e.json)。 |
| 05 验收 | 基线与修复后的 `check_reviews.py` 对本批原始候选均返回 0，实际检查 2 项。调度角色另外核对两项原值和条款，确认待查项交证据提供方。 |
| 06 报告 | 2 个字段差异，2 项新分析，0 复用、0 未分析、0 结构失败。两项的机械类别各 1；缺少权威站点原值、转换过程和拆分设计，原因仍待确认。 |
| 07 收尾 | 记录输入与候选版本。试跑交付 JSON 及本报告，归档状态为待负责人确认。 |
| 08 定向重做 | 从[单行启动提示词](.github/prompts/reanalyze-row.prompt.md)指定 sample-1/site。任务要求给出两份待取证据和可否定“新侧删零”的观察。用原事实，在新修订目录恢复，仅派回站点行一次。 |

## 单行重做为何曾返回错误的通过结论

原站点候选已通过，新修订目录尚为空。旧 08 示例把路径写死为旧目录，照例执行会返回 0。对同一个键检查新修订目录则返回 1，指出 `site: missing review`。修订后的 08 显式绑定启动任务中的事实文件、修订目录、记录键与字段。

补齐证据的责任属于逐行角色。它在 03–04 仅重做站点行，05 对新目录的指定行返回 0。取同批同键的权威源原文和新侧完整处理记录；若源值是 `7` 且新侧全程均为 `7`，即可排除该次由新系统删零。两份证据目前均未提供。[修订后的站点候选](validation/site-retry/d6135a50760995835a21e08f34eebaf38af76b72fd0e567acefcad775f43171e.json)

重做前后的旧数量文件摘要均以 `05d8085128b1` 开头，旧站点仍以 `22aa584b1d45` 开头，新站点则为 `84c1eb6ce1eb`。仅含站点的修订目录按整批校验返回 1，指出缺少 quantity；旧批两份候选重新整批校验仍返回 0。

## 两个工具反例

| 合成故障 | 修复前实际结果 | 修复后及恢复位置 |
| --- | --- | --- |
| 在事实副本中把站点机械类别改为 format-only，保持原值和规则不变 | 05 对站点返回 0。原摘要只覆盖值和规则。 | 05 根据规则重算类别并返回 2。回 02 从原输入重做比较，事实与首次文件逐字节相同，05 全批返回 0。 |
| 在规则副本中将 quantity 的规则设为空值 | 02 抛出 AttributeError，退出 1，与工具的输入错误约定不符。 | 02 给出无效字段规则提示并返回 2。恢复原规则后比较返回 0。 |

## 复查本次实际候选

从本例目录执行。前两个校验应成功；最后一个预期返回 1 并点名数量行。

```sh
mkdir -p artifacts
python3 compare.py old.csv new.csv rules.json > artifacts/replay-facts.json
python3 check_reviews.py artifacts/replay-facts.json validation/full
python3 check_reviews.py artifacts/replay-facts.json validation/site-retry --row sample-1 site
python3 check_reviews.py artifacts/replay-facts.json validation/site-retry
```
