# Agent Code & Test

[中文](README.md) · [Portfolio and API credit proposal](docs/project-brief.md) · [Product requirements](docs/product-requirements.en.md) · [Architecture](docs/architecture.md)

**Four runnable Codex workflows for Java and COBOL batch development, offline test handoff, and reconciliation of legacy and replacement system outputs.** Each workflow defines the agent’s role, step prompts, tool commands, acceptance criteria, and recovery point. The public implementations are independent rewrites with synthetic data. [Five tested launch prompts (Chinese)](#launch-prompts) · [Reusable design template](docs/templates/agent-design.md) · [Provenance](docs/provenance.md)

The same change, `007 → 7`, has two meanings in the sample. Quantity compares equal under the numeric rule. The site identifier differs under character-by-character comparison. To locate where the leading zeros disappeared, the investigator still needs the incoming record and a trace of the site value from parsing through export. [Codex investigation record](examples/result-differences/RUN-VALIDATION.md)

## Completed Codex runs

| Workflow | Observed on the public fixtures | Evidence |
| --- | --- | --- |
| [Java batch](docs/cases/java-batch.md) | An injected error changed the fee rule from “at least” to “greater than.” The Maven build on JDK 8 and the batch job both succeeded. For `100.00`, the job charged `0.00` against an independently derived fee of `2.00`, so the output comparison exited with 1. After the fix and rebuild, all three fees matched and all 3 JUnit tests passed. | [Boundary failure and recovery](examples/java-batch/RUN-VALIDATION.md#在哪里失败从哪里恢复) |
| [COBOL source generation](docs/cases/cobol-generation.md) | Checked a six-byte record against its COPY layout. When the host lacked a compiler, GnuCOBOL in Docker built the current candidate. Input `AA001Y` produced exactly `41 41 0a`. Verification on the intended deployment system is pending. | [Static checks, compile and execution](examples/cobol-generation/RUN-VALIDATION.md) |
| [Offline COBOL test handoff](docs/cases/cobol-offline-tests.md) | Prepared 3 cases and held 1 because the rule for a blank status was unresolved. Read back all 6 data files and confirmed that two expected outputs existed and were empty. A separate step checks the execution team's returned files. | [Packet preparation and receipt checks](examples/cobol-offline-tests/RUN-VALIDATION.md) |
| [Output reconciliation](docs/cases/result-differences.md) | Two subagents investigated quantity and site. A targeted recheck by record key and field (`sample-1/site`) produced only a revised site review. Independent SHA-256 comparisons before and after the recheck confirmed that the original facts file and both original reviews were unchanged. | [Dispatch, reviews and SHA-256 comparison](examples/result-differences/RUN-VALIDATION.md#从-readme-复制到两个新-codex-对话) |

### Replay the batch and the targeted recheck by record key and field

From the repository root, use Python 3.10 or later. These commands check the committed facts and reviews locally. No model account is required.

```sh
cd examples/result-differences
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/reviews
python3 check_reviews.py validation/readme-codex/facts.json validation/readme-codex/revision-01/reviews --row sample-1 site
```

The full-batch check covers two reviews. The targeted recheck by record key and field covers one. Both exit with 0. Remove `--row sample-1 site` from the second command and the checker exits with 1, reporting `quantity: missing review`. A pass verifies the selected reviews’ structure and assignment to the appropriate investigator. The cause still needs source evidence. Preservation of the original files was established separately by comparing each file’s SHA-256 before and after the recheck. [Recorded hashes and outstanding evidence](examples/result-differences/RUN-VALIDATION.md#从-readme-复制到两个新-codex-对话)

## Launch prompts

Open the repository root in Codex and copy the prompt from the relevant example page. The five tested prompts are in Chinese. For reconciliation, run the full batch first and use its facts file for the recheck.

- [Java batch generation and testing](examples/java-batch/README.md#codex-启动提示词)
- [COBOL source generation and compilation](examples/cobol-generation/README.md#codex-启动提示词)
- [Offline COBOL test preparation](examples/cobol-offline-tests/README.md#codex-启动提示词)
- [Output reconciliation for a full batch](examples/result-differences/README.md#整批调查启动提示词)
- [Targeted recheck by record key and field](examples/result-differences/README.md#按记录键和字段定向重查)

[Project manuals](examples/README.md) · [Java build workflow](docs/validation/java.md) · [COBOL build and handoff](docs/validation/cobol.md)

## The problem

Generated code is only part of delivery. Code and test expectations can inherit the same requirement error. A failed build can leave an older artifact that is accidentally executed. Prompt instructions may not enforce tool permissions. A repair can retain outdated test results, and a resumed task can reset its retry allowance.

The project translates these problems into explicit contracts for inputs, evidence, permissions, state, and acceptance. It is intended for developers, testers, and engineering owners designing trustworthy AI programming workflows.

## Implementation scope

The public workflows run Maven, JUnit, JaCoCo, GnuCOBOL and Python checkers from Codex. GitHub Actions also runs the [Java and COBOL fixtures](.github/workflows/examples.yml) and [documentation and reference-model checks](.github/workflows/verify.yml). Specification 2.2 defines requirements for a production executor, permission isolation and durable recovery. Those general-purpose components remain design work. The executable reference model exercises invalidation, budgets and recovery using synthetic states. [Architecture](docs/architecture.md) · [Verification scope](docs/verification.md)

## Proposed Grok API evaluation

This evaluation has yet to run. It would reuse the synthetic inputs, field rules and checker from the completed Codex runs. Grok would investigate both fields, then perform a targeted recheck by record key and field for `sample-1/site`. The evaluation would record tool arguments, exit codes, missing evidence, retries and token usage, and independently compare the original file hashes before and after the recheck. [Bilingual evaluation plan](docs/project-brief.md)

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
- **Derive expectations before execution.** Calculate fees for the three boundary amounts from the rule, then compare them with the output from the current build.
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
