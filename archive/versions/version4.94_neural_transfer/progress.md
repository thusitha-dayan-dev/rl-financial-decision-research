# v4.94 implementation ledger

2026-10-13. Implement v4.93 fixed protocol; no fits yet.

- Task 1 data contract: implemented; 7 focused tests pass.
- Task 2 model/trainer: implemented; 5 focused tests pass, including exact tiny interrupted/resumed custom training.
- Task 3 runner: implemented; initial 18 focused tests + 43 relevant regression tests passed; independent review fixes added with dedicated tests.
- Task 4 independent source review complete. Guarded TRAIN preflight PASS: 5 prepared artifact hashes, 130 source pins, 60 ordered features, exact 3-fold memberships/labels. 16.497 active seconds, zero registered fits. Final readiness receipt review complete; GO for the single generated-controls-first run.

Ruling: work in the existing codex/research-recovery checkout with new research files only. Current uncommitted/pinned research evidence and data are required; copying a clean branch would omit them. Production files remain unchanged; isolation is by new modules/version directory, not a new checkout. Cost if wrong: interference from concurrent edits, guarded by source fingerprints before execution.

Review fixes: cooling no longer sleeps while tree worker computes; unfinished tree attempts are never refitted automatically and parent-death watchdog terminates worker; initial update-zero checkpoint exists; runtime dependencies expanded; literal saved-array metrics/decisions independent of report helpers.

Ruling: an uncheckpointable tree reaching the cooling boundary stops the study incomplete and terminates its worker instead of silently working through cooling. This preserves budget/cooling integrity; cost is potentially stopping before the six-hour ceiling.

Final focused suite: 24 passed; independent reviewer also ran 24/24. Relevant regression suite: 43 passed. Preflight log and receipt saved. No registered training started.
