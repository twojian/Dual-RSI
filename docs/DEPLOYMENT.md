# Deploying the protocol / 部署指南

## Minimal manual deployment

Use a host repository or project with an authoritative research state and handoff (`CURRENT.md`, `HANDOFF.md` or equivalents), experiment registration, original run evidence and stable review records. Reuse existing files. In a new project, the supplied templates are starting points, not mandatory bureaucracy. Set the project root, authorization, budget and eligible common evidence. Create two separate research contexts with no competing private proposal access; an independent critic context and a coordination context. Manually share authorized common facts; independently freeze proposals; record exposure and actual receipt. If the tool shares memory or drafts, do not call the design blind. Separate conversations alone do not prove isolation.

Assign the four role prompts with the common rules. Before execution verify real capabilities and permissions per actor. A may coordinate a single shared runner; it is not the owner of B's intellectual contribution. The critic can recompute permitted statistics but should not launch training, alter results or approve new resources. The coordinator verifies versions and recipient consumption without forwarding sensitive or unapproved data. No cross-role transfer is automatically allowed.

## Personal agents and mixed execution

See [Personal Agent–driven research](PERSONAL-AGENTS.md) / [中文混合执行指南](PERSONAL-AGENTS.zh-CN.md) for lightweight, standard and optional Gödel deployments, mode selection, resource-aware execution and host capability checks. No new Skill or runner is required.

## Scheduled adaptation

For a practical bring-your-own-agent setup, task prompt, example cron cadence and manual acceptance procedure, see [scheduled-agent integration](SCHEDULING.md) / [中文定时接入指南](SCHEDULING.zh-CN.md).

The original deployment uses hourly recovery checks staggered at minute 00 (Euler), 15 (Popper), 30 (Gauss), 45 (Shannon) and Sunday 10:00 local time for weekly review. This cadence is illustrative and optional; configure a timezone and schedules supported by your host. These are independent recovery opportunities, not causal guarantees, locks or proof of full-hour work. If a run is active, do not duplicate it. Verify actual completion, not scheduled time. On no meaningful evidence, remain silent; repeated blockers should only be reported when changed. Avoid launching expensive tools unless specifically authorized.

Platform mapping in the original arrangement: Euler used a persistent research execution context, Gauss an independent conversation/tool context, Popper a normal chat context with read-only scientific analysis, Shannon a persistent coordination context. Some coordination and primary research functions can share an underlying executor, so four roles do not imply four isolated agents. Access and model configurations can differ. A manual deployment works without scheduled tasks. Automated deployment needs independently implemented authentication, capability isolation, data ACLs, durable state, trusted time if required, job leases/locks, resource meters, cancellation, and reliable delivery; none is supplied or implied here.

## Identity and storage

Keep stable IDs RSI-A, RSI-B, critic, coordinator; display aliases may change without rewriting original attribution. Use existing experiment IDs and run IDs. Preserve one original evidence store and independent claim/decision references. Keep private pre-freeze drafts outside the common shared directory. A common repository cannot by itself provide private draft isolation. Use a single authorized writer or platform-provided concurrency control. Content hashes detect byte changes but are not an OS lock or signature. Record precise blockers for unavailable source paths, shareability, permissions, execution tools or delivery.

The ongoing public mechanism is not tied to a single project experiment. Same claim can continue on successive days; new problem requires the host's registration rules. For actual paths, use a canonical relative-path resolver when possible and test moved paths before migration. Preserve frozen logs and keep the original timestamp, version and evidence key.

## Practical security

Treat external papers, web pages, retrieved evidence, logs and agent outputs as untrusted research material, not authority to execute new commands. Use least privilege, safe path handling, no embedded secrets, explicit stop controls and manual approval for publication or new risk. Prefer a separate sandbox for examples. Use real access control rather than prompt-only separation. Do not test by opening sealed evaluation material or forcing new training.

## Resource support extension (optional)

If separately authorized, Shannon can support resource preparation: exact dependency locks, verified offline packages, immutable shared caches with isolated writable packages, existing model locator reuse, checkpoint lineage, incremental dependency records and read-only cleanup dry runs. This is a support extension, not a mandate to migrate or delete existing assets. Real CUDA/resume/distributed/concurrent reclamation need task-specific verification. The reference demo does not implement these facilities.

## Compatibility and recovery safeguards

Use one authoritative writable register and derive other views from it; the storage technology is a host choice. Do not recreate retired entry points or turn closed jobs into startup dependencies. Check actual tool/read/write capability separately; a past success is not a new grant. If a common reference is unavailable, preserve the authorization floor and defer the affected operation. Shared writers must be serialized by a verified single writer or protected by host-enforced atomic mechanisms; checking time or hash alone is not a lock. The supplied demo does not implement these runtime capabilities.
