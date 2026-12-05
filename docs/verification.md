# Verification / 验证范围

## What runs / 可运行范围

`reference/gate_model.py` is a standard-library Python reference model of selected specification 2.2 gates. It uses synthetic states, integer revision identities and abstract receipts. It verifies predicates and selected transitions; it neither generates application code nor executes an actual project toolchain.

模型用于检查门槛与部分状态变化，不执行真实业务代码。受信任动作代表“已经取得工具或人工证据”，模型本身不证明这些证据真实。

Run:

```bash
python3 -m reference.gate_model
python3 -m reference.gate_model --output artifacts/gate-checks.json
```

## Public starter run / 公开示例实跑

The [public starters](../examples/README.md) have a separate executable check. The recorded run used Java 8 and Maven to compile the synthetic batch, run JUnit, produce a coverage report and compare its command-line output with the three independently specified boundary values. GnuCOBOL compiled the example main program with its COPY member. Its returned bytes and exit codes matched the three runnable cases; the fourth case was held. Python checks also exercised missing receipts, mismatched bytes, incomplete static analysis and duplicate comparison keys. [Public starter run](https://github.com/popyun/agent-code-test/actions/runs/47479293517)

以上实跑针对公开重写的合成作业。原业务程序的专有构建环境、目标方言及生产数据仍需各项目自行验收。

## Reproducible baseline / 可复现基线

| Item | Scope | Baseline |
| --- | --- | --- |
| Targeted assertions / 定向断言 | Positive path, missing/failing/unknown evidence, stale receipts, roles, budgets and boundary illustration | 46 passed |
| Gate truth table / 门槛组合 | Seven mandatory checks plus oracle, controls and unresolved-business flags | 1,024 combinations |
| Bounded exploration / 有界迁移 | 14 event types, two initial states, maximum depth 4 | 18,312 transition checks |
| Distinct states / 不同状态 | Union of explored states | 6,289 |

The machine-readable baseline is [verification-baseline.json](verification-baseline.json). It records a source hash for the exact reference model used. Re-run the script and compare its result when modifying the model; change the baseline intentionally only after reviewing the specification and counterexamples.

基线对应当前公开脚本，不是从历史稿直接复制的效果数据。测试数量不说明业务效果，也不是生产环境验收。

## Checked properties / 已检查性质

- A pilot pass implies an engineering pass / 试点通过必须有工程通过。
- Missing, failing, unknown, uncommitted or model-authored mandatory receipts cannot pass / 缺失或无权证据不能放行。
- Source, interface, environment, rule and checker changes invalidate affected evidence / 依赖变化使旧证据失效。
- Late results for older source revisions cannot become current / 旧修订结果晚到不覆盖当前事实。
- Input, driver, case and oracle changes affect trial results / 数据、驱动、用例和预期变化需要复检。
- Recovery retains the source-repair allowance / 恢复不重置源码修正预算。
- Failed execution remains failed even if analysis succeeds / 分析完成不把实绩改绿。
- Optional coverage blocks only when it is declared required / 基础范围不强制追加覆盖平台。

An explanatory case compares the independently stated condition `x > 0` with an incorrect candidate `x >= 0`. Their results differ at zero. This illustrates an oracle boundary; it is not real application execution.

## What remains unverified / 未验证范围

Actual filesystem isolation, links and race conditions; real engineering tool receipts and dependency loading; application semantics; real serialization fixtures; human oracle correctness; side-effect transactions; arbitrary concurrency; production executor behavior; separate test-material budgets; actual drivers and timeout behavior.

The truth table checks the selected definitions, and bounded exploration checks fourteen event types through depth four. It is not an unbounded proof, an independent implementation audit or a measure of real code-generation accuracy.

真值表和有界迁移属于抽象逻辑检查。实际权限、构建、业务预期、驱动、时间推进和任意并发仍须按真实验收验证。

## Real integration acceptance / 真实接入验收

| ID | Required scenario / 必需场景 |
| --- | --- |
| V01 | Ambiguous or mutable authoritative inputs / 歧义及可变输入 |
| V02 | Missing source location or owner confirmation / 来源与确认缺失 |
| V03 | False-positive/negative rule checks and malformed input / 误报、漏检及数据错误 |
| V04 | Old, partial or late artifacts after a failed engineering check / 失败后的旧或半成品 |
| V05 | Out-of-scope tools, concurrent repair and resumed budgets / 越界、并发和预算恢复 |
| V06 | Correlated code/oracle boundary error / 同源边界错误 |
| V07 | Actual normal, boundary and abnormal behavior / 真实正常、边界与异常 |
| V08 | Requirement, interface, source, case, oracle, data or driver changes / 变更失效 |
| V09 | Tool, environment, parameter and rule changes / 复用键变化 |
| V10 | Missing capability, expired exception or false non-applicability / 能力、例外及适用范围 |
| V11 | Timeout, interruption and lost acknowledgements / 超时、中断和回执丢失 |
| V12 | Valid positive path, draft path and bounded evaluation claims / 正向路径及评价边界 |

All twelve real integration scenarios remain **not run** in this repository's initial public baseline.
