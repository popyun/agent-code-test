# Agent Code & Test

**A specification and reference model for agent-assisted code generation, testing, and controlled repair.**

[中文](README.md) · [Product requirements](docs/product-requirements.en.md) · [Architecture](docs/architecture.md) · [Design history](CHANGELOG.md) · [Verification](docs/verification.md)

Agent Code & Test explores how to turn AI-assisted programming into a reviewable engineering workflow. Start from requirements and approved rules, generate candidate code, check it with real tools, and validate behavior against independently confirmed expectations. Repairs, dependency changes, and resumed tasks must not inherit stale success claims.

**Current stage: specification 2.2 and an executable logic reference model.** This repository includes requirements, stage contracts, risk controls, and an offline gate model using synthetic states. Model-provider integration, a production executor, filesystem isolation, and real project build/test adapters are planned work.

## Practice cases and design template

The following guides are in Chinese. The cases use synthetic examples to explain design and acceptance decisions.

- [Java batch generation and testing](docs/cases/java-batch.md) and its [build and verification workflow](docs/validation/java.md)
- [COBOL source generation](docs/cases/cobol-generation.md), [offline test preparation](docs/cases/cobol-offline-tests.md), and the [target-environment verification workflow](docs/validation/cobol.md)
- [Investigating differences between system outputs](docs/cases/result-differences.md)
- [Reusable Agent design template](docs/templates/agent-design.md)

Each case has a separate, independently written starter: [Java batch](examples/java-batch/README.md), [COBOL generation](examples/cobol-generation/README.md), [offline test packets](examples/cobol-offline-tests/README.md), and [output comparison](examples/result-differences/README.md). The material inventories map each original attachment's role to a public example, a description, or a private-only entry.

## The problem

Generated code is only part of delivery. Code and test expectations can inherit the same requirement error. A failed build can leave an older artifact that is accidentally executed. Prompt instructions may not enforce tool permissions. A repair can retain outdated test results, and a resumed task can reset its retry allowance.

The project translates these problems into explicit contracts for inputs, evidence, permissions, state, and acceptance. It is intended for developers, testers, and engineering owners designing trustworthy AI programming workflows.

## Capabilities and status

| Capability | Defined behavior | Current status |
| --- | --- | --- |
| Requirement preparation | Freeze authoritative inputs and locate key conditions, mappings, and source evidence | Documented specification |
| Candidate production | Generate from templates, interfaces, and rules; preserve uncertainty and repair proposals | Specified; generation integration planned |
| Engineering checks | Separate format checks, actual build or project validation, static checks, and requirement comparison | Contracts documented; adapters planned |
| Test preparation | Associate critical requirements with behavior assertions and trace test cases back to their sources | Documented specification |
| Actual validation | Independent expectations, input/driver checks, real execution, failure analysis, and optional coverage analysis | Specified; real project acceptance not run |
| Execution controls | Permission boundaries, revision identity, committed evidence, bounded retries, recovery, and invalidation | Specified; selected gates represented in the abstract model |
| Logic checks | Positive and negative cases, a gate truth table, and bounded state transitions | Executable and reproducible |

Documented requirements are not implemented runtime features. The reference model treats roles and tool evidence as abstract inputs; it cannot establish actual isolation, real build provenance, or the truth of a business expectation.

## Workflow

```mermaid
flowchart LR
    I[Freeze inputs rules interfaces and independent expectations] --> A[A Requirement preparation]
    A --> B[B Candidate production]
    B --> C[C Engineering and semantic checks]
    C --> G[Engineering conclusion]
    C --> D[D Test preparation and traceability]
    D --> E[E Actual execution and analysis]
    E --> P[Pilot conclusion for selected cases]
```

An engineering conclusion requires current evidence for the current candidate. A pilot conclusion additionally requires requirement review, independent expectations, and actual case execution. Candidate documents may still be prepared without a runtime environment, with unavailable checks explicitly recorded as not run.

## Design principles

- **Models propose; tools and owners supply evidence.** A model cannot approve its own expected behavior, rewrite an authoritative budget, or invent execution results.
- **Evidence is revision-bound.** Changes to requirements, interfaces, rules, checkers, environments, source, data, or drivers invalidate the affected conclusions.
- **Capability gaps remain visible.** Missing tools and undecidable checks cannot be recorded as passed or not applicable.
- **Repair is bounded.** A logical task retains its allowance across stages, restarts, and run directories. Repeated failures without new evidence stop automatic work.
- **Generated expectations are candidates.** If a requirement says greater than a threshold but code uses greater than or equal, an independently confirmed equality case should expose the error.
- **Failure evidence is preserved.** Analysis explains a failure. A fix creates a new revision and a new execution result.

## Run the reference model

Use Python 3.10 or newer. Only the standard library is required.

```bash
git clone https://github.com/popyun/agent-code-test.git
cd agent-code-test
python3 -m reference.gate_model
```

Save the complete result:

```bash
python3 -m reference.gate_model --output artifacts/gate-checks.json
```

The current baseline contains 46 targeted assertions, 1,024 gate combinations, and 18,312 transition checks across 14 event types at a maximum depth of four, reaching 6,289 distinct states. See the [baseline](docs/verification-baseline.json) and [method and limitations](docs/verification.md). These are abstract logic checks, not a code-generation accuracy benchmark or a business-correctness measurement.

## Using the repository

1. Read the [requirements](docs/product-requirements.en.md) to understand three delivery conclusions and twelve contracts.
2. Use the [architecture](docs/architecture.md) to separate input owners, models, the executor, tools, and reviewers.
3. Adapt the [prompt contracts](docs/prompt-contracts.md) for candidate inputs and outputs.
4. Run the model to examine stale results, missing evidence, durable budgets, and independent expectations.
5. Integrate one small real-project adapter and verify its acceptance conditions before expanding automation.

## Design evolution

| Specification | Main change |
| --- | --- |
| 0.1 | Defined stages for requirement conversion, generation, engineering checks, and test preparation |
| 2.0 | Organized five work packages; introduced artifact identity, execution controls, and independent validation |
| 2.1 | Consolidated repeated rules, clarified implementation dependencies, and moved input/oracle preparation earlier |
| 2.2 | Addressed ten risk classes; defined permissions, state, commit/recovery, reuse dependencies, and delivery gates; ran bounded logic checks |

Specification 2.2 is the initial public baseline. Earlier entries describe design iterations, not historical runtime releases. See [CHANGELOG](CHANGELOG.md) for the reasoning behind each change.

## Next steps

Implement a small project executor, immutable input and artifact records, an actual engineering adapter, independent cases, and recovery validation. Automate data generation, drivers, scheduling, and coverage only after measuring the complete cost and benefit. The [roadmap](docs/roadmap.md) defines evidence required to advance.

## Contributing and license

Issues proposing ambiguous requirements, state counterexamples, or adapter ideas are welcome. Use a public, minimal reproduction and include the version, expectation, observed behavior, and evidence. See [CONTRIBUTING](CONTRIBUTING.md).

The rewritten public documentation and reference code are distributed under the [MIT License](LICENSE). See [provenance](docs/provenance.md) for scope and attribution.
