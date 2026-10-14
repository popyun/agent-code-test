# Agent Code & Test Product Requirements

Specification: 2.2. Stage: documented design and an executable logic reference model. The contracts below describe the intended workflow; see [verification](verification.md) for what actually runs today.

## 1 Goal and delivery scope

Help developers and testers produce candidate code, engineering evidence, and test material from authoritative requirements, interfaces, templates, and rules. The first integration should cover one project profile and one critical path.

| Purpose | Required evidence | Conclusion |
| --- | --- | --- |
| Draft preparation | Located source inputs, bound revisions, candidate code and cases | Uncertainty may remain; unavailable checks are explicitly not run |
| Engineering verification | Execution controls, current source, actual project tools and applicable rules | Does not establish business correctness |
| Pilot validation | Engineering evidence, requirement review, traceability, independent expectations, input/driver checks and actual cases | Limited to selected requirements, cases and environment |

Without a runtime environment, manually managed drafts can still be prepared. A model cannot downgrade the declared purpose after failure and call the original task successful. The workflow does not deploy or publish code automatically.

## 2 Inputs and decision evidence

### K01 Frozen inputs

The project profile binds requirements, interface/data definitions, templates, rules, tool/environment versions, arguments and necessary encoding contracts. Owners resolve ambiguous authority. Generation, checks and analysis consume a frozen snapshot or a genuinely immutable version.

Shared dependencies require verified locking or immutable release references. Matching hashes before and after a call do not establish that inputs stayed unchanged during execution. Unprovable required dependencies leave engineering verification unresolved.

### K02 Rules and capabilities

Each rule has one normative definition. Its index records identity, version, applicability, severity, method, evidence and exceptions. List implemented tooling, human review or unavailable capability per rule, with implementation versions and validation cases.

Missing capability is not a pass; missing tooling is not proof of non-applicability. Exceptions bind the approved rule, owner, object, revision and expiry and are rechecked at advancement and final evaluation. They cannot waive actual execution, artifact identity or protected inputs.

### K03 Independent expectations

Before producing a candidate revision for a pilot, an owner freezes the mapping between critical requirements, cases and behavior assertions. Record source locations, inputs, expected outputs/status, confirmer and applicable version. Boundary cases distinguish equality and both sides; abnormal behavior follows the requirement.

Expectations come from independent calculation or a requirement-verified baseline, not reverse engineering of the candidate. Models propose candidates; owners confirm them. Changes create a new version and execution while retaining earlier failures. Checker-development cases and frozen evaluation cases remain distinct.

Engineering evidence can exist without confirmed business expectations, but cannot become a pilot conclusion. Moving an engineering candidate into a pilot requires independent confirmation followed by regeneration or independent candidate review and a committed validation revision.

## 3 Execution controls

### K04 Permissions and explicit exceptions

Models read bound inputs and write proposals or analysis drafts. They cannot write authoritative state, budgets, approvals, committed source or execution evidence. The executor validates proposals and commits revisions; tools run in isolated job directories.

Boundaries cover every exposed tool, child command and resolved destination. A wrapper is insufficient if arbitrary out-of-scope commands remain available. Unverified isolation blocks automated engineering verification.

Authorized dependency additions happen before freezing without overwriting existing content. Later missing dependencies require a new input version and revalidation. Compatibility-directory updates use operation identity and an expected-old-value check, point to verified artifacts and do not modify deployment directories.

### K05 Identity and commit

Preserve task_id across a logical task. Use run_id, source_revision, attempt_id and execution_id for execution, immutable source, stage attempt and actual testing.

Receipts bind inputs, rules, tools, environment, source, cases, oracle, data and driver. Engineering receipts establish actual inputs and newly produced artifacts; execution identifies the actual artifact invoked. Existence and model-written success fields are insufficient.

Verify temporary output before committing a complete version and switching its references and state together. Recheck dependencies at commit. Late results for old revisions remain historical. Committed evidence is immutable; consumers do not guess the newest same-named file.

### K06 State and recovery

Execution status, quality verdict and validity are separate. A completed tool can report failed quality. Only committed, passing, trusted and dependency-matching receipts satisfy required gates.

Recovery checks the ledger, dependencies, committed versions and job status. Partial output never becomes a pass by directory scanning. Lost acknowledgements require checking actual effects and operation identity before repeating side effects. Tools and polling have finite deadlines; timeout does not mean success. Unresolvable status requires human handling.

### K07 Bounded repair

Source and test material have separate finite task-wide repair allowances; the initial proposal is three each, subject to project approval. Reserve durably before acting; interruption and no-op attempts still consume allowance. Recovery, concurrency and new directories cannot reset it. An undefined allowance permits no automatic repair.

Default repairs are approved format/template patches with verifiable preconditions. Business conditions, interface layout, types, initialization and oracle changes require owner handling. Repeated failure without new evidence or a new regression stops automatic work.

### K08 Dependency invalidation

| Change | Minimum invalidation |
| --- | --- |
| Requirement or mapping | Preparation, production, comparison, traceability, independent confirmation and related cases |
| Source | Format, engineering checks, comparison, actual execution and coverage; review traceability |
| Interface or template | Production basis, engineering, data layout, traceability and execution |
| Rule, profile, tool or environment | Dependent production/checks; affected actual engineering and execution |
| Case, oracle, data or driver | Relevant traceability, input/driver validation, execution and analysis |

Reuse keys include direct dependencies, rules, profile, implementation versions, necessary environment and valid approvals. Without reliable dependencies, conservatively repeat downstream checks. Invalid evidence immediately invalidates dependent delivery claims; retain history.

## 4 Work packages

### K09 Stages and gates

| Package | Work | Distinct evidence |
| --- | --- | --- |
| A Requirement preparation | Structure source inputs, mappings, conditions and uncertainty | Critical content remains locatable in original inputs |
| B Candidate production | Template/interface-driven generation and basic checks | Consistent provenance and required engineering conventions |
| C Engineering and semantics | Actual project checks, static rules and original requirement comparison | Current artifacts and semantic differences evaluated separately |
| D Test preparation | Case/oracle association and bidirectional traceability | Direct behavior assertions and visible missing coverage |
| E Actual validation | Input checks, execution, failure and coverage analysis | Assertions linked to current actual results |

Engineering conclusions may end at C's engineering gates. A complete pilot continues through D and E with business confirmation. Format/expanded semantics, generation/traceability and result/coverage analysis are complementary checks, not interchangeable evidence.

### K10 Data and actual assertions

Validate serialization, byte layout and interface inputs against approved contracts and independent fixtures. A single algorithm encoding and decoding its own output is insufficient. Normal, boundary and abnormal cases check outputs and specified state; the presence of a log does not establish correct handling.

Failure analysis reads original evidence. Repairs use new revisions and executions. Coverage uses the current execution; missing coverage or injection evidence remains unverified. Declare required coverage before a task; percentages cannot replace business assertions.

### K11 Prompt contracts

Provide shared context once: purpose, bound revisions, rules, capabilities, proposal scope and unresolved items. Outputs include provenance, object, location, evidence, proposals and uncertainty; incomplete records cannot be accepted.

Model reports are candidates. Named owners confirm critical differences, traceability and independent expectations. The executor checks identity and version relationships, not business truth. Share one issue register and report conclusions, blockers and next actions.

## 5 Acceptance and implementation

### K12 Acceptance boundary

Engineering passes require valid controls, a current production basis, basic checks, actual engineering tools and every required rule. Pilot passes additionally require comparison and traceability confirmation, independent expectations, all applicable input/driver checks, actual required assertions and no unresolved critical issue. Required failed checks cannot be removed to obtain success.

Acceptance covers ambiguous/mutable inputs; missing provenance; checker false positives/negatives; old and uncommitted artifacts; tool scope; restored budgets; correlated boundary errors; actual normal/boundary/error behavior; interface/data changes; cache versions; expired exceptions; timeout/recovery; and a valid positive path.

Implement S0 evidence and baseline, S1 controls, S2 shared checks, S3 an actual pilot, and S4 measured expansion. Existing controlled probes and small fixtures validate tools without requiring a completed automated pilot first.

Evaluate frozen cases with independently labeled errors and concrete detection/false-positive counts, model/tool invocations, review/rework and maintenance time. Small samples do not establish overall accuracy. Real project acceptance has not run; the [reference model](verification.md) checks selected abstract gates only.
