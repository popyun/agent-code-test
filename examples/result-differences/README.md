# 差异分析开发参考

这个独立重写的脚本校验比较键和字段规则，保留原始字段值，按行生成调查记录。例子中两列均从 `007` 变为 `7`。数量列按数值比较，结果为 format-only；站点标识逐字符比较，结果为 value-difference。

```sh
python3 compare.py old.csv new.csv rules.json
```

上述命令在本目录运行。每条输出都包含对象、字段、设计出处以及覆盖原值、现值和规则的摘要。重复键或字段规则缺失会在比较前报错。新旧任一侧缺行则保留该行及其缺失侧。调查记录为假设、反证和下一步确认保留空位，供后续人工或模型填写。

摘要只能支持其覆盖的输入。未来增加模型判断缓存时还应绑定设计摘录、提示词、模型和校验规则版本。多轮归档、工作簿生成与人工确认流程见原型案例。

[整批调查与按记录键和字段定向重查的实跑记录](RUN-VALIDATION.md) · [加载 Agent、逐步提示词与验收条件](AGENT-WORKFLOW.md) · [原案例](../../docs/cases/result-differences.md) · [附件用途与公开对应物](materials.md)

## 整批调查启动提示词

在 Codex 中打开 `agent-code-test` 仓库根目录，将下面整段粘贴到新对话。每次运行选用新的输出目录。

```text
进入 examples/result-differences。
读取 .github/agents/diff-coordinator.agent.md 和 .github/prompts/analyze-differences.prompt.md，以 diff-coordinator 的身份按 AGENT-WORKFLOW.md 的 01–07 步实际执行。
本次全量比较 old.csv、new.csv、rules.json。
新建批次 artifacts/codex-01（已存在就换新编号），用 python3 compare.py old.csv new.csv rules.json 生成该批的 facts.json，候选写入该批的 reviews/。
请实际使用 Codex 子 Agent 派工。
让子 Agent 读取 .github/agents/diff-row.agent.md 和 prompts/04-investigate.md，分别调查 sample-1 的 quantity 和 site，每项只写所派行的候选。
若当前会话无法委派，按步骤 03 输出可交给独立 Codex 对话的任务并停在待派工。
等候选返回后，用 check_reviews.py 对该批 facts.json 和 reviews/ 做整批校验，报告两项的机械比较类别、原因还缺什么证据、实际派工和校验结果。
最后给出本次批次路径，供单行重跑使用。
```

## 按记录键和字段定向重查

先完成整批调查。以下示例使用原批次 `artifacts/codex-01`，记录键为 `sample-1`，字段为 `site`。如果批次编号不同，将提示词中所有批次路径换成实际路径，再把整段发给新的 Codex 对话。

```text
进入 examples/result-differences。
读取 .github/agents/diff-coordinator.agent.md 和 .github/prompts/reanalyze-row.prompt.md，以 diff-coordinator 的身份从 prompts/08-rerun-row.md 开始。
原批次为 artifacts/codex-01，记录键为 sample-1，字段为 site。
只重跑这一行。
上次还无法判断是否由新系统删掉站点前导零，这次请明确需要的两份证据，并给出一个能推翻该推断的观察。
先核对原批 facts.json、reviews/ 和已有意见，保存原批所有候选文件的 SHA-256。
保留原批，在其下新建 revision-01/reviews/（已有则换新修订号）。
实际派一个 Codex 子 Agent，要求它读取 .github/agents/diff-row.agent.md 和 prompts/04-investigate.md，只写新修订中的 site 候选。
若无法委派，返回该行的交接材料并标为待派工。
收到候选后执行 python3 check_reviews.py artifacts/codex-01/facts.json artifacts/codex-01/revision-01/reviews --row sample-1 site，修订号随实际目录替换。
报告退出码、该行结论及证据缺口，复核原批候选摘要，包括 quantity。
确认新修订只有 site 的候选，验收范围写为该行。
```
