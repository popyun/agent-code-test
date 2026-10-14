# Roadmap / 实施路线

Specification 2.2 defines the target. The initial public repository contains documentation and the gate reference model. The following work is planned, not completed runtime functionality.

| Step | Work / 工作 | Evidence to advance / 进入下一步的依据 |
| --- | --- | --- |
| S0 Establish a pilot / 确认试点 | Select one real profile, authoritative inputs, rules, an actual toolchain and independent case expectations; measure the existing process | Required inputs and owners are available; tooling gaps and baseline cost are recorded |
| S1 Controlled executor / 执行控制 | Isolate proposals/tools, freeze inputs, commit artifacts, persist state/budgets and recover operations | Invalid evidence and out-of-scope writes are rejected in actual tests |
| S2 Shared checks / 共用检查 | Implement verified rule, identity, format and serialization checks with explicit capability limits | False positives, missed cases and unsupported rules are honestly classified |
| S3 Actual pilot / 真实试点 | Connect generation, comparison, traceability and manually driven execution | Required V01–V12 scenarios run with independent evidence; review and maintenance costs included |
| S4 Measured automation / 按收益扩展 | Automate repeated data/driver/scheduling/coverage work, then consider additional profiles or precise incremental execution | New scope has its own acceptance; measured benefit justifies integration and maintenance |

S0 can use existing controlled tools. S1 uses small frozen fixtures instead of requiring a complete generated application. S2 validates already selected rules. S3 uses expectations confirmed before the trial candidate revision. This avoids circular prerequisites.

S0使用现有受控工具，S1用小样例验证控制，S2再接规则，S3才贯通业务。资料用途与工程用途选择各自必要前提，不能为了准备文档先要求一个完整试点通过。

## Contribution priorities / 优先贡献

1. Minimal reproducible counterexamples for identity, recovery and invalidation / 身份、恢复和失效反例。
2. A small adapter with genuine invocation and artifact evidence / 带真实调用与产物证据的适配器。
3. Actual permission and lost-acknowledgement tests / 权限及回执丢失验证。
4. Independent requirement-to-assertion examples / 原需求到独立断言的例子。

Provider choice, UI, databases and multi-agent scheduling follow actual integration needs rather than expanding the initial scope.
