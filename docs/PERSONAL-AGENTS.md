# Personal Agent–driven research

[简体中文](PERSONAL-AGENTS.zh-CN.md) · [Scheduling](SCHEDULING.md) · [Protocol](PROTOCOL.md)

Dual-RSI is a way to organize and execute scientific research, not a new agent runtime, required Skill or collection of model accounts. Roles, execution modes and schedules are separate decisions.

## 1. Deployment profiles

| Profile | Responsibilities | Suggested cadence |
| --- | --- | --- |
| Lightweight | Two separately maintained researcher contexts; criticism and handoff on demand | Manual or a few checks per day |
| Standard | Euler, Gauss, Popper and Shannon | Staggered hourly recovery or slower |
| Extended | Same core plus optional Gödel | Risk review according to need and new evidence |

## 2. Mixed-mode deployment example

| Role | Suggested environment | Example local schedule |
| --- | --- | --- |
| Euler | Personal Agent; authorized local compute or Codex on demand | :00 |
| Popper | Separate Chat review context; authorized Work if needed | :15 |
| Gauss | Separate Chat / Agent research context or independently authorized compute | :30 |
| Shannon | Personal Agent for evidence and recovery | :45 |
| Gödel (optional) | Separate system-risk review context | :55 |

This anonymized example draws on real mixed-mode deployment experience, not a full production configuration or a measured agent-performance claim. One personal agent may cover multiple responsibilities without becoming multiple physically isolated executors. Protect private competing proposals with actual access controls; label unverified isolation non-blind. Names and schedules cannot establish permissions, model identity or thread isolation.

## 3. Connect your own agents

1. Prepare a private research project with a goal, eligible evidence, authoritative state and permitted tools. Complete the [authorization template](../templates/authorization.json).
2. Configure existing host-supported personal agents or conversations with [AGENTS.md](../AGENTS.md), the [protocol](PROTOCOL.md) and individual [role prompts](../prompts/en/). Maintain separate researcher contexts. For local execution, verify actual device connection, working directory and permissions.
3. Copy the startup prompt from [Scheduling](SCHEDULING.md), specify the role, actual project entry, permission, budget and recovery state. Configure recurrence, time zone and context in the host scheduler; read back the configuration and next run. Use manual recovery when unavailable.
4. Before enabling recurrence, complete one bounded manual cycle with approved non-sensitive evidence: independently freeze proposals, run a permitted test, obtain Popper's independent criticism and Shannon's receipt/consumption checks. Reopen the contexts and verify recovery without duplicate execution.
5. For complex reasoning, long workflows or implementation, choose an authorized Chat, Work, Codex or equivalent executor. Transfer the frozen proposal, necessary inputs, permitted actions, budget and stop condition. Return original evidence and distinguish designer, executor and reviewer. If automatic delegation is unavailable, hand off manually.
6. Check real job state. Empty checks are not research rounds; staggering is not locking. Pause affected branches when authorization expires, budget runs out or the lead stops work. Verify whether running jobs actually terminate after pausing the schedule.

Official ChatGPT references: [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), [Scheduled tasks](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt), [Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex). Availability depends on account and workspace. The repository does not create tasks.

## 4. Resource-aware execution

Select modes by reasoning and tool needs, actual permissions, research value and remaining resources. A small counterexample need not become a long execution job; do not omit necessary controls just to save usage. At a resource limit, preserve recovery state and continue other lawful work if valuable rather than switching modes to evade limits. Allowances may be shared and delegation may incur usage; check actual account records and [official usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits). Unknown costs are N/A; no fixed savings are claimed.

## 5. Optional Gödel

[Gödel](../prompts/en/godel.md) examines role conflicts, direction drift, unauthorized operations, premature proposal disclosure, misidentified evidence, duplicate jobs, concurrency and recovery risks. Distinguish incidents, supported risks and untested possibilities. Report original evidence, impact, minimal correction and acceptance conditions. The lead authorizes changes; an authorized executor implements them; Gödel rechecks independently. It does not replace Popper, act as an approval gate, assign resources or modify rules.

## 6. Other agent hosts

| Host capability | Fallback |
| --- | --- |
| Persistent role/state | Explicit saved state and manual recovery |
| Scheduling | Manual trigger or existing CLI/API with a scheduler |
| Actual context separation | Record exposure and label comparison non-blind |
| Tool and file permissions | Authorized executor and minimal evidence return |
| Durable evidence and receipt | Existing authoritative records, approved storage, recipient read-back |
| Locks, budgets, cancellation | Verified single writer, human authorization, defer conflicts |

Prompts, project instructions, Skills and CLI/API are optional integration methods. A scheduler needs an actual supported agent execution entry. Validate each host separately; the offline example is not a host integration test.
