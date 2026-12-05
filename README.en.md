# Agent Code & Test

[中文](README.md) · [Portfolio and API credit proposal](docs/project-brief.md) · [Product requirements](docs/product-requirements.en.md) · [Architecture](docs/architecture.md)

**Four runnable Codex workflows for Java and COBOL batch development, offline test handoff, and reconciliation of legacy and replacement system outputs.** Each workflow defines the agent’s role, step prompts, tool commands, acceptance criteria, and recovery point. The public implementations are independent rewrites with synthetic data. [Five tested launch prompts (Chinese)](README.md#在-codex-里直接运行四个-agent) · [Reusable design template](docs/templates/agent-design.md) · [Provenance](docs/provenance.md)

Should a change from `007` to `7` fail a migration check? In the sample, the quantity is numerically equal, while the site identifier has changed. The coordinator dispatched a separate investigation for each field. When asked to revisit the site, it preserved the original quantity review byte for byte. The comparison tool establishes what changed. The agent explains which records would distinguish a change in the source data from a conversion during processing. [Batch and single-row run record](examples/result-differences/RUN-VALIDATION.md)

## What the four workflows demonstrated

| Workflow | Observed on the public fixtures | Evidence |
| --- | --- | --- |
| [Java batch](docs/cases/java-batch.md) | Built the whole Maven project on JDK 8. The resulting class produced the independently calculated fee for all three amounts below, at, and above the threshold. All 3 JUnit tests passed. JaCoCo recorded 8/13 lines and 5/8 branches. | [15-step run and boundary-error recovery](examples/java-batch/RUN-VALIDATION.md) |
| [COBOL source generation](docs/cases/cobol-generation.md) | Checked a six-byte record against its COPY layout. When the host lacked a compiler, GnuCOBOL in Docker built the current candidate. Input `AA001Y` produced exactly `41 41 0a`. Verification on the intended deployment system is pending. | [Static checks, compile and execution](examples/cobol-generation/RUN-VALIDATION.md) |
| [Offline COBOL test handoff](docs/cases/cobol-offline-tests.md) | Prepared 3 cases and held 1 because the rule for a blank status was unresolved. Read back all 6 data files and confirmed that two expected outputs existed and were empty. A separate step checks the execution team's returned files. | [Packet preparation and receipt checks](examples/cobol-offline-tests/RUN-VALIDATION.md) |
| [Output reconciliation](docs/cases/result-differences.md) | Two subagents investigated quantity and site. A fresh conversation reran only `sample-1/site`. The revision contained one review, and both original reviews retained their SHA-256 hashes. | [Dispatch, review files and replay commands](examples/result-differences/RUN-VALIDATION.md) |

### Replay the single-row check

From the repository root, use Python 3.10 or later. These commands check the committed facts and reviews locally. No model account is required.

```sh
cd examples/result-differences
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/reviews
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/revision-01/reviews --row sample-1 site
```

The first check covers two rows and the second covers one. Both exit with 0. Remove `--row sample-1 site` from the second command and the checker exits with 1, reporting the missing quantity review. To start a fresh investigation, open the repository root in Codex and paste one of the five original prompts. The prompts and detailed run logs are in Chinese. [Launch prompts](README.md#在-codex-里直接运行四个-agent) · [Project manuals](examples/README.md) · [Java build workflow](docs/validation/java.md) · [COBOL build and handoff](docs/validation/cobol.md)

## The problem

Generated code is only part of delivery. Code and test expectations can inherit the same requirement error. A failed build can leave an older artifact that is accidentally executed. Prompt instructions may not enforce tool permissions. A repair can retain outdated test results, and a resumed task can reset its retry allowance.

The project translates these problems into explicit contracts for inputs, evidence, permissions, state, and acceptance. It is intended for developers, testers, and engineering owners designing trustworthy AI programming workflows.

## Implementation scope and next experiment

The public workflows run Maven, JUnit, JaCoCo, GnuCOBOL and Python checkers from Codex. GitHub Actions also runs the [Java and COBOL fixtures](.github/workflows/examples.yml) and [documentation and reference-model checks](.github/workflows/verify.yml). Specification 2.2 defines requirements for a production executor, permission isolation and durable recovery. Those general-purpose components remain design work. The executable reference model exercises invalidation, budgets and recovery using synthetic states. [Architecture](docs/architecture.md) · [Verification scope](docs/verification.md)

**Proposed Grok API experiment.** Start with the two-field comparison. Give Grok the same synthetic inputs, field rules and tool contracts as the Codex baseline. Check which fields it investigates, whether it identifies missing evidence and whether a targeted retry touches only the requested field. Record tool arguments, exit codes, retries and token usage. The Grok evaluation is pending. [Bilingual project brief and evaluation plan](docs/project-brief.md)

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

## Production executor roadmap

The next production milestone is to connect an executor to one real project, bind inputs, build artifacts and recovery records to verifiable revisions, and test the result with independent cases. [Roadmap](docs/roadmap.md)

## Contributing and license

Issues proposing ambiguous requirements, state counterexamples, or adapter ideas are welcome. Use a public, minimal reproduction and include the version, expectation, observed behavior, and evidence. See [CONTRIBUTING](CONTRIBUTING.md).

The rewritten public documentation and reference code are distributed under the [MIT License](LICENSE). See [provenance](docs/provenance.md) for scope and attribution.
