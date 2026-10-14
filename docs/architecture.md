# Architecture / 架构

Specification 2.2. The production components below are defined contracts; the executable implementation in this repository is the abstract gate model.

## Roles / 职责

| Role | Responsibility / 职责 | Authority boundary / 权限边界 |
| --- | --- | --- |
| Requirement owner | Confirm source authority, critical requirements and independent expectations / 确认原件、关键需求与独立预期 | Can approve version-bound business decisions; model output is candidate material |
| Model task | Prepare requirements, propose code, cases, differences and repairs / 生成候选与分析 | Cannot approve itself or write authoritative receipts, budgets or actual results |
| Executor | Bind inputs, invoke tools, enforce state/permissions and commit evidence / 绑定、调用、限制与提交 | Needs verified isolation and persistent state; a prompt is insufficient |
| Tool adapter | Run actual project checks and tests / 执行真实工程检查与测试 | Identifies actual inputs, artifacts, arguments and execution |
| Reviewer | Confirm critical differences and traceability / 复核关键差分及追溯 | Approvals bind object, version, scope and expiry |

## Three outputs / 三类结论

```mermaid
flowchart TD
    S[Bound authoritative inputs] --> D[Draft candidate]
    D --> B[Basic checks and actual engineering tool]
    B --> G[Engineering evidence]
    G --> R[Requirement review and test traceability]
    O[Independently confirmed expectations] --> R
    R --> X[Input and driver checks plus actual execution]
    X --> P[Pilot evidence for selected cases]
    C[Verified execution controls] --> B
    C --> X
```

A draft does not imply engineering success; engineering success does not imply a pilot pass. A pilot pass is not a deployment operation or proof for all inputs.

资料、工程和试点分别判断。资料缺运行环境可以继续整理；工程不能缺真实工具及规则；试点不能缺独立预期与实际断言。

## Evidence identities / 证据身份

- `task_id`: stable logical task and durable budgets / 稳定任务及预算。
- `run_id`: one execution attempt or resumed session / 一次执行或恢复。
- `source_revision`: immutable candidate source / 不可变源码修订。
- `attempt_id`: one stage/tool attempt / 阶段或工具尝试。
- `execution_id`: one actual test execution / 实际测试执行。

Receipts bind direct dependencies, rules, profiles, tools, environments and approvals. Each receipt has execution status, quality verdict, commit state, authoring authority and a dependency identity. The reference model represents identities with integers and receipts with dataclasses; a real implementation requires actual artifacts and trusted tool/approval records.

回执包含执行状态、质量结论和有效性，不能只维护一个“通过”字段。源码内容相同也不意味着工具、环境、例外或运行产物身份相同。

## Commit and recovery / 提交与恢复

Proposals stay writable in a private staging area. The executor validates them, creates immutable revisions and commits complete evidence. Consumers read committed references. Late results for previous revisions remain historical. Recovery inspects a durable ledger and actual side effects before retrying.

模型只改提案，执行器提交修订；已提交原件、审批及实绩只读。外部依赖追加和兼容目录更新是受控例外，通过操作ID及旧值核对恢复。缺可靠权限或账本时不假装已具备执行控制。

## First integration / 首次接入

Choose one project profile, one real engineering tool and a small independently confirmed case set. Implement isolation, immutable inputs, receipts, bounded repair and recovery before automatic generation. An adapter should define the actual project validation operation and its evidence; a project without a traditional compilation step still needs explicit source identity and engineering checks.

先接一个真实配置，验证能力及门槛，不先建设平台、数据库或多Agent调度。并发、副作用和文件隔离必须在真实环境单独验收，不能从参考模型结果推断。
