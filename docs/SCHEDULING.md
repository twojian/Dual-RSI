# Bring your own agents: scheduled research

[Mixed-mode deployment](PERSONAL-AGENTS.md)

[简体中文](SCHEDULING.zh-CN.md) · [Deployment](DEPLOYMENT.md) · [Protocol](PROTOCOL.md)

Dual-RSI is a protocol, not a scheduler or a running agent service. Use the agents and execution environment you already have. A host that supports only interactive chat can still run the manual workflow; it cannot execute unattended simply because it reads a prompt. Do not install another orchestration platform just to follow this guide.

## 1. Prepare the private research workspace

Keep your research project separate from the public repository. Reuse your current project root, authoritative experiment register, state and handoff records, and original run logs. Make [AGENTS.md](../AGENTS.md), the [protocol](PROTOCOL.md) and role instructions available to each task at a known version. Copy [authorization.json](../templates/authorization.json) into your private project, fill the real scope and obtain human approval. The template starts unauthorized; copying it does not grant permission. Keep credentials outside prompts and source control.

Confirm per actor: which evidence is readable and permitted for the task, which computation is actually available, which destinations are writable, who may receive evidence, the time window and cumulative resource limits. Separate private pre-freeze drafts from the common qualified evidence. If your host cannot enforce or establish isolation, report comparisons as non-blind.

## 2. Create four role contexts (not four new model accounts)

Use a separate task/context per logical role as supported by your host. Different role names alone do not establish isolation. The same underlying runner may execute authorized designs for both researchers, with distinct design and execution attribution. If the host shares memory, inspect and limit exposure; never feed unfrozen competing drafts to another researcher.

| Logical task | Load these instructions | Primary responsibility |
| --- | --- | --- |
| Euler (RSI-A) | [euler.md](../prompts/en/euler.md) | Research and shared execution coordination; cannot veto Gauss on scientific grounds |
| Gauss (RSI-B) | [gauss.md](../prompts/en/gauss.md) | Independent scientific problems, designs and authorized validation |
| Popper | [popper.md](../prompts/en/popper.md) | Independent criticism and permitted read-only recomputation; recuse from own candidate comparisons |
| Shannon | [shannon.md](../prompts/en/shannon.md) | Verify evidence version, access, receipt and actual consumption; no new research execution |
| Gödel (optional) | [godel.md](../prompts/en/godel.md) | Independent system-risk review, not approval or scientific verdicts |
| Weekly review (optional) | [weekly-review.md](../prompts/en/weekly-review.md) | Review existing evidence and research benefit; no new training |

## 3. Configure a task in your own scheduler

For hosts with native scheduled-agent tasks, create one recurring task per role, assign the corresponding context and permitted tools, and paste the starter prompt below with the actual values. For a host with a supported CLI/API and unattended execution, a system scheduler can invoke your own reviewed runner with the same role prompt and state references. For example, use cron on a suitable Linux host or Task Scheduler on Windows. A cron entry by itself cannot launch a conversational model. This repository does not provide a runner, CLI integration, background agent service or credentials.

Example cadence, in a deliberately selected host timezone (local time here; configure the actual timezone and verify next-run times). The cron column is illustrative standard five-field cron for a host that supports it, not shell commands or an install script. Account for timezone and daylight-saving changes if applicable.

| Task | Schedule | Cron example |
| --- | --- | --- |
| Euler | Hourly at :00 | `0 * * * *` |
| Popper | Hourly at :15 | `15 * * * *` |
| Gauss | Hourly at :30 | `30 * * * *` |
| Shannon | Hourly at :45 | `45 * * * *` |
| Gödel (optional) | Hourly at :55 | `55 * * * *` |
| Weekly review | Sunday 10:00 | `0 10 * * 0` |

Use this starter prompt for each task, substituting the appropriate role file and approved workspace references. Paste the actual common and role rules into a task if it cannot reliably load the files; keep track of their version. Do not paste private data or secrets.

```text
Role: [Euler / Gauss / Popper / Shannon / Gödel (optional) / weekly review]
Private project root: [actual authorized location]
Common rules: [accessible AGENTS.md and PROTOCOL.md version]
Role instructions: [accessible role prompt version]
State and handoff: [actual authoritative entries]
Current authorization: [approved reference and scope]

On each scheduled trigger, verify the current rules, authority, real job
status, evidence changes, and remaining budget. Recover the relevant
scientific problem from its existing registered state. Do not treat the
trigger as a new research round or authorization. Follow the role rules.
Use only eligible evidence and permitted actions. Do not read unfrozen
competing proposals or sealed evaluation material. For shared jobs and
writes, require a verified single writer or real host mutual exclusion;
if uncertain, defer the conflicting operation and continue non-conflicting
work. Never re-submit an active or completed job without a new justified
and authorized run. Save actual results or an accurate recovery point.
Use existing evidence keys and obtain recipient consumption confirmation
where required. Report meaningful changes or a changed actionable blocker;
otherwise remain silent where supported. Stop on revoked/expired authority,
exhausted budget or human stop instruction.
```

Staggering start times does not guarantee ordering, completion or mutual exclusion. Check real job state, authorization and recipient acknowledgments; handle retries idempotently using stable run/evidence keys. Ensure the host provides actual exclusive writes or a verified single writer. No prompt substitutes for access controls, locks, cancellation or resource accounting.

## 4. Verify one manual cycle before enabling recurrence

1. Check the role's real read/write capabilities with an approved, non-sensitive fixture; verify read-back separately from successful writes.
2. Give Euler and Gauss the same qualified facts for one question. Each privately records a [proposal](../templates/proposal.md) with a prediction, baseline and falsification condition; record exposure and freeze before exchanging candidates.
3. Run only an approved bounded experiment or reuse qualified existing evidence. Preserve [run](../templates/run.json) and original evidence; distinguish designer, executor and reviewer.
4. Popper independently checks the claim against original evidence and records a [decision](../templates/decision.md). Shannon verifies [handoff](../templates/handoff.md), recipient access and consumption. If a requirement cannot be verified, mark it pending; don't invent success.
5. Reopen each context and verify it resumes from actual state rather than repeating the experiment. Test that an idle check, an unavailable dependency and an active job do not create duplicate runs. Enable only the tasks whose host capabilities and permissions are actually verified.

## 5. Operate without turning the scheduler into the research objective

Track actual execution time and resource use if available, verified evidence and decisions, and unresolved blockers. Do not require a result at every trigger. A scientific question can span days; register a new experiment only under your existing project rules when the question changes materially. Reuse original evidence and retain important negative results. The optional weekly review should ask whether the second researcher produced additional verified insight at comparable cost, not count messages or task invocations.

If a scheduler or agent lacks execution, shared evidence or safe persistent state, keep that branch manual or deferred. Record the exact missing capability. Revoking the scheduler does not necessarily cancel a running job: use your host's actual cancellation mechanism and verify the terminal state. Never enable publication or new spending through this guide.

The supplied [offline example](../examples/README.md) checks a synthetic evidence fixture. It is useful for understanding the protocol but does not test your host scheduler, agent independence, access control, or delivery guarantees.
