# Contributing / 贡献说明

Useful contributions include state counterexamples, ambiguous requirements, small verified adapters and independently confirmed input/assertion fixtures.

欢迎提交状态反例、需求歧义、小范围真实适配器及独立确认样例。

Include:

1. Specification/model version and the affected contract / 版本及条款。
2. Minimal public input or event sequence / 可公开最小输入或事件链。
3. Expected versus observed behavior / 预期与实际。
4. Evidence and its scope / 证据及适用边界。

Run `python3 -m reference.gate_model` before submitting model changes. Check whether the change needs an intentional update to `docs/verification-baseline.json`, and explain changes in counts or gate outcomes.

Run `python3 scripts/check_repository.py` to check local documentation links and the committed model source/result. The GitHub workflow runs both checks on supported Python versions; its results are repository checks, not real application acceptance.

Preserve immutable evidence and existing counterexamples. Proposed runtime features must identify actual tools and acceptance evidence; documentation or passing abstract checks alone cannot be labeled a verified real integration.

保留失败证据与原反例，说明基线变化。提交材料使用合成或有权公开的数据；不要包含凭据、客户资料或内部模板。
