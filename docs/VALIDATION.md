# Reference validation / 参考实现验证

These checks cover the portable offline reference, not a production migration. Earlier Linux validation used Python 3.13.5 without network, API or GPU.

## Reproduced verifier defects and corrections

| Mutation (unsigned manifest and relevant receipts rehashed) | Earlier verifier | Regression check |
|---|---|---|
| False conclusion and changed critic identity | Accepted | Rejected |
| Repeated binary input under a different sample ID, preserving group size and class balance | Accepted | Rejected |
| Duplicate JSON status key | Accepted | Rejected |

The reference verifier validates the fixed fixture's expected metadata, sample support, proposal and decision contents; rejects duplicate JSON keys, nonfinite constants and malformed prediction columns; and independently recomputes grouped metrics. These checks are deliberately specific to the synthetic format, not an automated judge of general scientific claims. See `examples/test-results.txt`.

The same generated 24-row fixture has three balanced groups of eight: Euler shortcut 16/24 (66.67% group-equal), Gauss rule 24/24 (100%), simple parity baseline 24/24 (100%). These are constructed results, not agent performance or algorithmic novelty. The exact fixture and verifier are independently inspectable; unsigned hashes and scripted receipts do not authenticate senders or establish trusted timing or isolation.

## Portable rule review

Retain the existing three evaluation rubrics, independent scientific rights, permission floor and current evidence boundaries. Clarify the difference between a completed research round and a scheduled check; require critic recusal in comparisons involving its own candidate; distinguish capability/read/write/consumption; check scientific reuse, not just duplicate jobs; prevent obsolete dependencies, redundant full reloads and competing writable authorities; require actual mutual exclusion for conflicting writes, with a verified single writer or deferral when unavailable; retain essential evidence and bound storage. No new management database, score, schedule or research workflow is added. These are proposed portable rules, not tests of their enforcement in a real host. Host-specific corrections remain subject to the lead's approval.

Targeted release scans and hash checks cover the packaged files only; no comprehensive security, privacy or licensing certification is implied. Production adoption, actual cross-role isolation, trusted authentication/time, shared-run serialization, independent receipt flow, real recovery and comparative research benefit remain untested in this release. Fresh Windows/Linux/macOS validation is required before claiming cross-platform support.

## GitHub staging revision

A clean Git clone with `core.autocrlf=true` reproduced `hash mismatch: common.json` before the fix. The staging revision disables checkout text conversion for these byte-hashed files and explicitly writes JSON with LF. A fifteenth regression compares regenerated evidence byte-for-byte with the packaged reference. This is a Linux Git checkout simulation, not a native Windows test.

## Documentation and recovery-clock revision

Native Windows with CPython 3.12.8: the offline demo and independent verification of generated and packaged reference outputs succeeded; all 15 regression tests passed, including byte equality. The English owner-selected WebP was converted losslessly from its decoded pixels to PNG (702 × 531); the approved Chinese PNG (1448 × 1086) was copied byte-for-byte. The README illustrations use repository-local PNGs. The clock is an optional recovery schedule, not a research round, dependency, or lock. No protocol, scientific example, verifier, or runtime guarantee was changed.

## Personal Agent documentation preview
Native Windows, CPython 3.12.8: a fresh offline demo and verification of both regenerated and packaged evidence passed; all 15 unit tests passed. The optional five-role layout is a scheduling example only. Static documentation and local render checks are separate from functional tests. No live multi-agent deployment, autonomy, isolation, model execution, or production scheduler is validated by the fixture. The preview does not change the reference program or verifier.
