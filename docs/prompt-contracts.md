# Prompt Contracts / 提示词契约

These are task-interface templates for a future integration. They do not call a model provider or enforce permissions. The executor supplies frozen inputs and independently evaluates candidate outputs.

这些契约用于后续接入，不是已运行的模型提示词服务。提示词引用绑定版本的规则正文，不在每个任务复制全量规范。

## Shared context / 共享上下文

Every task receives the declared purpose, immutable input references, current candidate revision, applicable rule IDs and versions, available tool capabilities, permitted proposal targets and unresolved issues.

```text
Task purpose: draft | engineering | pilot
Input snapshot: <bound immutable reference>
Candidate revision: <revision or not-yet-produced>
Applicable rules: <IDs, versions, normative references>
Capabilities: <verified tools, manual checks, unsupported checks>
Allowed outputs: <proposal and analysis staging locations>
Unresolved decisions: <issue IDs and owners>
```

Never invent missing input facts or execution results. Conflicting rules become issues. A model may recommend a verdict but cannot update the authoritative state, budget or approval record.

不猜测原件，不填造实绩，不改权威清单。规则冲突交对应负责人确认。

## Task contracts / 任务契约

| Package | Required input | Candidate output | Acceptance owned by |
| --- | --- | --- | --- |
| A Preparation | Original requirements and authority selections | Structured requirements, source locations, mappings, ambiguity register | Owner and structural checks |
| B Production | A material, approved templates/interfaces/rules | Candidate source, provenance and explicit assumptions | Executor and engineering tools |
| C Analysis | Current actual tool receipts and original requirements | Rule findings, source locations, requirement differences | Tools and designated reviewers |
| D Test preparation | Requirements, mappings, approved oracle and test format | Cases, direct assertions and bidirectional traceability | Shared structural checks and reviewer |
| E Result analysis | Current immutable actual test evidence and optional coverage | Failure explanation, missing evidence and proposed follow-up | Actual assertions and reviewers |

## Output envelope / 输出字段

```json
{
  "task_id": "example-task",
  "candidate_revision": "example-revision",
  "input_refs": ["example-input-snapshot"],
  "artifact_proposals": [],
  "findings": [
    {
      "id": "example-finding",
      "rule_or_requirement_id": "example-requirement",
      "object_ref": "example-object",
      "source_location": "example-section",
      "evidence_ref": "example-evidence",
      "recommended_verdict": "UNDETERMINED",
      "proposed_action": "request owner clarification"
    }
  ],
  "uncertainties": ["example unresolved boundary condition"]
}
```

The example is a candidate envelope, not a successful tool receipt. Missing references cannot be promoted to evidence. A future executor must validate structure, identity and provenance before accepting an output.

## Repair proposals / 修正提案

A repair proposal identifies its target revision, triggering evidence, approved precondition, patch and affected dependencies. It cannot change business expectations, interfaces or protected inputs by default. Budget reservation happens outside the prompt, before the repair action.

修正输出必须说明目标修订、失败依据、批准前提、补丁和复检范围；修改预期、布局或业务条件须交负责人。重试次数由持久账本控制，不能让模型自己重新计数。
