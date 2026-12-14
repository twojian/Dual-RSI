# Dual-RSI

**Two Researchers. Independent Criticism. Evidence Decides.**

An evidence-driven protocol for autonomous scientific research, built around two independent researchers, scientific falsification, and reproducible experiments.

[简体中文](README.zh-CN.md) · [Protocol](docs/PROTOCOL.md) · [Bring your own agents](#bring-your-own-agents) · [Scheduling](docs/SCHEDULING.md) · [Quick start](#quick-start) · [Validation](docs/VALIDATION.md)

![Circular research recovery clock: Euler at :00, Popper at :15, Gauss at :30, Shannon at :45](assets/research-clock-en.png)

_This is a configurable research recovery schedule, not a mandatory research round, task dependency, or lock._

> **Current scope:** a portable research protocol, bilingual agent instructions, evidence templates, and a runnable offline reference example. Dual-RSI is not yet a standalone multi-agent runtime. Licensing and public distribution require owner approval.

## Why Dual-RSI?

Running more experiments is not the same as doing better science. A research agent can repeatedly optimize a metric while relying on a shortcut, overlooking a simpler baseline, or carrying an incorrect assumption into the next experiment.

Dual-RSI is designed to make scientific disagreement productive. Two researchers develop their own hypotheses and algorithms. An independent critic challenges the explanations. An evidence coordinator checks that the material needed to reproduce and continue the work actually reaches its intended recipient.

The goal is not consensus between agents. It is to make research decisions that can survive independent examination.

## How it works

The two researchers have equal scientific standing. Shared execution is a resource decision, not a transfer of scientific ownership.

| Role | Responsibility |
| --- | --- |
| **Euler — RSI-A** | Discover problems, develop mathematical mechanisms, implement and test algorithms; coordinate shared execution. |
| **Gauss — RSI-B** | Independently discover problems, develop competing explanations and algorithms, and verify them with authorized evidence. |
| **Popper — Scientific critic** | Recompute key results, seek counterexamples and stronger baselines, and challenge claims. Recuse from independent comparisons involving its own candidate. |
| **Shannon — Evidence coordinator** | Verify evidence versions, delivery, receipt and research continuity; resolve missing or conflicting handoffs. |

A human research lead controls objectives, budgets, permissions and publication. The four names are role aliases, not model names or authorship claims.

## Design principles

- **Independent proposals before comparison.** Share qualified common facts; freeze competing proposals separately before revealing them. Unverified isolation must be labeled non-blind.
- **Science before metrics.** Use competing hypotheses, mathematical reasoning, strong simple baselines and discriminating experiments. A negative result can be a scientific gain.
- **Evidence before conclusions.** Keep sufficient original predictions, labels, group definitions, versions, configurations and failure cases for independent recomputation.
- **One shared run, traceable contributions.** Distinguish the proposer, designer, executor and reviewer. Reuse one authoritative evidence record; serialize conflicting writes with real host controls.
- **Continue across experiments, not calendar days.** Recover from actual state and evidence. A scientific problem may span multiple days; a new problem follows the host's registration rules.
- **Bounded autonomy.** Respect explicit data and resource authorization. Idle checks and blocked work are not completed research rounds. No progress means no mandatory report.

## Bring your own agents

1. Read [AGENTS.md](AGENTS.md) and the [research protocol](docs/PROTOCOL.md). Copy the [authorization template](templates/authorization.json) into your private project and define the allowed evidence, actions, budget and stop conditions.
2. Create separate research contexts for Euler and Gauss, plus critic and coordinator contexts. Give each the common rules and the appropriate [role instructions](prompts/en/). Chinese instructions are in [prompts/zh/](prompts/zh/).
3. Share only qualified common facts. Independently record and freeze proposals using the [proposal template](templates/proposal.md). Verify actual isolation before using the term blind.
4. Execute only authorized experiments. Reuse your existing logs and register; the [run template](templates/run.json) and [handoff template](templates/handoff.md) provide minimal starting points.
5. Have Popper independently challenge the evidence and Shannon verify actual delivery and consumption. Record the resulting [scientific decision](templates/decision.md), then recover the next round from the real evidence.

Manual use needs no dedicated orchestration platform. Scheduled execution, authentication, isolation, concurrency control and reliable cross-agent messaging require host implementations; they are not supplied by the reference demo. See the [deployment guide](docs/DEPLOYMENT.md).

## Schedule research tasks

If your agent host supports scheduled execution, use the [scheduled-agent integration guide](docs/SCHEDULING.md) to load the common protocol and individual role instructions. Verify one manual research cycle before enabling the host scheduler.

| Task | Example local schedule |
| --- | --- |
| Euler | Every hour at :00 |
| Popper | Every hour at :15 |
| Gauss | Every hour at :30 |
| Shannon | Every hour at :45 |
| Weekly review (optional) | Sunday 10:00 |

These are configurable recovery opportunities, not dependency guarantees or locks. Your agent host provides execution, credentials, access isolation, resource accounting and message delivery. This repository does not create scheduled jobs or launch models.

## Quick start

From the extracted repository root, use Python 3.10 or newer. The example uses only the Python standard library. No GPU, model weights, API key or network access is required. Choose a new output directory if one already exists.

```bash
python tools/demo.py --out demo-output
python tools/verify.py demo-output
python -m unittest discover -s tests -v
```

The reference experiment contains 24 synthetic samples across three equally weighted groups. A source shortcut succeeds on the development groups but fails under a controlled shift.

| Predetermined rule | Development 1 | Development 2 | Stress group | Group-equal accuracy |
| --- | ---: | ---: | ---: | ---: |
| Euler: source shortcut | 100% | 100% | 0% | 66.67% |
| Gauss: relation rule | 100% | 100% | 100% | 100% |
| Simple parity baseline | 100% | 100% | 100% | 100% |

**Decision:** reject the shortcut generalization claim. The relation rule ties the simpler baseline, so the example establishes no novel algorithm.

The offline example and verifier passed 15 regression tests on Windows, including malformed evidence, repeated sample support and rehashed false conclusions. See [validation](docs/VALIDATION.md) and [reference outputs](examples/README.md).

This is a scripted synthetic example, not a measurement of real agents' scientific ability. The verifier checks this bounded fixture; unsigned hashes and scripted receipts do not authenticate authors or prove independence.

## Project structure

```text
AGENTS.md       Common research rules
prompts/        Four role instructions and weekly review (EN / 中文)
docs/           Protocol, deployment, evaluation and release boundaries
assets/         Bilingual research clocks
templates/      Authorization, proposal, run, handoff and decision records
tools/          Offline reference demo and verifier
tests/          Regression tests
examples/       Synthetic evidence and recorded reference outputs
```

## Research evaluation and roadmap

The question worth testing is whether a second independent researcher produces additional verified scientific insight at comparable total cost, beyond a single researcher doing self-criticism. More messages, more experiments, or more agents do not establish that benefit.

- [x] Portable dual-researcher protocol and bilingual role prompts.
- [x] Minimal evidence records and a runnable synthetic reference example.
- [x] Reference verifier regressions and clarification of critical protocol boundaries.
- [ ] Verify real cross-role isolation, authorized execution, handoff and recovery in a host environment.
- [ ] Evaluate single- versus dual-researcher workflows under matched evidence and resource budgets.
- [ ] Consider optional runtime integrations if real research needs justify them.

The checked items refer to artifacts in this repository, not proof of production deployment or superior research performance. Read the [evaluation guide](docs/EVALUATION.md) for denominators, coverage, cost and scientific contribution attribution.

## Related work

Dual-RSI sits alongside efforts in autonomous experimentation, scientific discovery and multi-agent orchestration. Useful references include [autoresearch](https://github.com/karpathy/autoresearch), [The AI Scientist](https://github.com/SakanaAI/AI-Scientist), [MetaGPT](https://github.com/FoundationAgents/MetaGPT) and [AutoGen](https://github.com/microsoft/autogen). The comparison is contextual, not a claim of superiority, affiliation, or established novelty.

## Release status, contribution and citation

This repository contains a portable research protocol and a bounded reference implementation. No private research data, unpublished results, sealed assessments, credentials or production task identifiers are included. See [provenance and limitations](docs/PROVENANCE.md).

The most useful future contributions are reproducible failure cases, minimal fixes, portable deployment evidence, and fair comparative evaluations—not additional roles or process for its own sake.

The copyright holder has not yet approved a license or publication. See [release review](docs/RELEASE.md). Complete [CITATION.cff.example](CITATION.cff.example) with confirmed author and version metadata before publishing; no DOI has been assigned. The historical scientists are role names only.
