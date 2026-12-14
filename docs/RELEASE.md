# Release plan / 公开发布方案

## Recommended scope

Release an independent `dual-rsi` repository: protocol, bilingual prompts, templates, minimal offline demo and tested integrity checks. Publication and versioned releases require owner approval. Do not copy the active research project, its Git history, datasets, original logs, task IDs, credentials, unapproved source or unpublished experimental results. A paper about a research method and a paper about the researcher system are separate contributions; publishing one must not preempt the other. Review institutional, collaborator, IP, data/license and intended venue policies before disclosure. Public release may make later removal impossible in other users' copies.

## Release checklist (owner approval required)

- [ ] Compare the portable adaptation with the current effective local protocol and authorized role rules; verify all intended public content is releasable. Do not expose private drafts or sealed benchmarks.
- [ ] Review every file, generated artifact, image metadata, filename, embedded data, example command and Git history for secrets, identifying details, protected material or unapproved research results. Use an independent clean repository and a content allowlist. Automatic scans are only one check.
- [ ] Confirm author display names, affiliations if wanted, contributor rights, attribution and name availability. Do not use names of the role aliases as authors.
- [ ] Select exact license(s) and add their official text. A possible choice is MIT or Apache-2.0 for code, CC BY 4.0 for documentation/prompts with explicit scope. MIT permits commercial use; Apache-2.0 includes an express patent grant. CC BY 4.0 permits adaptation and commercial reuse with attribution. Select only after reviewing rights; use no restrictive noncommercial label if claiming standard open-source software. No license file is supplied because the owner has not chosen one.
- [ ] Fill `CITATION.cff.example` with the confirmed human author(s), actual repository URL and release date/version; rename to `CITATION.cff`. Do not invent a DOI or identity.
- [ ] Run tests and the demo on a fresh machine/environment; check Windows/Linux/macOS if claiming support. Verify manifest and all examples. No claims of API integration, full automation, security guarantees or agent performance without separate tests.
- [ ] Create a new private repository for staging; review a clean first commit, then explicitly approve conversion to public. Add a GitHub Release (e.g. v0.1.0) only after approval. Publish the immutable version with a changelog. Optionally link Zenodo and obtain the version DOI through the actual public release; check returned metadata before citing.

## Related work and positioning (initial scan, not a novelty review)

- The AI Scientist — https://arxiv.org/abs/2408.06292; end-to-end automated ML research and review. Published Nature article: https://doi.org/10.1038/s41586-026-10265-5.
- The AI Scientist-v2 — https://arxiv.org/abs/2504.08066; https://github.com/auto-res/AI-Scientist-v2; agentic tree search and experiment management.
- AI co-scientist — https://arxiv.org/abs/2502.18864; https://doi.org/10.1038/s41586-026-10644-y; multi-agent generation, critique, ranking and evolving hypotheses.
- EvoScientist — https://arxiv.org/abs/2603.08127; evolving research strategies and multi-agent research. Abstract-level lead only.

Dual-RSI's proposed public emphasis is equal scientific exploration with separate computation ownership, explicit pre-exchange freeze/exposure status, minimal verified evidence handoff, and evaluation of whether an independent researcher adds net value over self-refutation. These elements and their combination are **not claimed unprecedented**. A full-paper comparison and controlled equal-budget experiments are prerequisites for an academic novelty or performance claim.

## Platforms and next steps

GitHub: primary versioned code/protocol repository. Zenodo: immutable archival release and citation DOI. A public technical article or project page can explain the approach and link a fixed release. Consider a technical report/preprint only after a systematic literature review and genuinely independent experimental evaluation; do not present the offline demo as a research benchmark. No external publication is performed by the demo.

Official guidance (checked during preparation):
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
- https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content
- https://help.zenodo.org/docs/vcs/enable-repository/
- https://choosealicense.com/licenses/
- https://creativecommons.org/licenses/by/4.0/
