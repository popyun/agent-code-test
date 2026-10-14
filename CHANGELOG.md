# Design History / 方案迭代记录

The first public repository snapshot uses specification 2.2. These entries explain earlier design iterations reconstructed from project documents; they are not historical binary releases, production deployments or backdated Git commits.

仓库首次公开以2.2规格为基线。下面记录方案为什么改变，并不表示这些版本均已运行或发布。

## 2.2 — Contracts and logical review / 约束与逻辑复核

- Turned ten risk classes into twelve explicit contracts / 将十类风险落实为十二项约束。
- Separated execution status, quality verdict and evidence validity / 区分执行、质量与有效性。
- Defined immutable revisions, current artifact identity and complete commit/recovery / 明确修订、提交及恢复。
- Prevented missing capabilities from becoming passed or not applicable / 缺能力不能假通过。
- Included rule, checker, environment, oracle, data and driver versions in invalidation / 扩展变更失效依赖。
- Restricted model authority and defined protected evidence, approved exceptions and durable repair allowances / 限制模型权限及有限修正。
- Corrected a scope conflict: an engineering conclusion can end at engineering gates; a pilot needs additional business and runtime evidence / 修正工程与试点前提混淆。
- Ran the reference model: 46 targeted assertions, 1,024 gate combinations and bounded transition checks / 完成有限逻辑检查，真实接入仍待验收。

## 2.1 — Consolidation and order / 精简与顺序

- Consolidated repeated role, permission, artifact and acceptance rules / 合并重复规范。
- Moved source and independent-oracle preparation before trial generation / 将原件和独立预期前置。
- Defined a dependency-based implementation sequence / 按依赖确定实施顺序。
- Expanded interface/template invalidation beyond rebuilding alone / 接口或模板变化不能只重做工程构建。
- Added concrete locations, failure chains and examples for ten risks / 为十项风险写明环节及例子。

## 2.0 — Evidence and control / 证据与治理

- Organized preparation, production, engineering review, test preparation and actual validation into five work packages / 五个工作包。
- Proposed centralized rule references and project profiles / 统一规则与配置入口。
- Introduced artifact identity, executor boundaries and independent validation / 引入成果身份及执行治理。
- Distinguished generated material, engineering evidence and selected-case validation / 区分不同完成结论。

## 0.1 — Initial staged design / 初始阶段结构

- Established requirement conversion, candidate generation, format/build/static checks, comparison and test preparation / 初步划分生产与检查阶段。
- Preserved original inputs, bounded repair and real-tool evidence as intended requirements / 确立原件保护、有限修正与真实工具依据。

## Initial public packaging / 首次公开整理

- Rewrote documentation around generic interfaces and engineering tools / 公开版按通用接口和工具重写。
- Added Chinese and English introductions, architecture, prompt contracts, a roadmap and reproducible validation instructions / 补齐中英文介绍及复现方式。
- Published an abstract standard-library reference model, keeping planned runtime components visibly separate / 公开逻辑参考模型并明确实现边界。
- Preserved project-specific source records locally rather than including raw conversation extracts or private templates / 原始资料及专用模板保留在本地。
