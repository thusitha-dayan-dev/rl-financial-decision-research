# SDD ledger — plan: docs/superpowers/plans/2026-10-07-research-recovery.md

Task1 in progress. Task2 and Task3 not started. Authorized inline implementation.

Ruling: Work in existing checkout on new codex/research-recovery branch. The
scientific run recipes use this workspace's uncommitted source and absolute
artifact paths; native worktrees do not copy that state. Preserve unrelated
changes and record task-specific files rather than moving or resetting them.
This is branch separation, not filesystem isolation; no concurrent source edits
outside each assigned file set are permitted.

Ruling: Skill bash workspace helper is unavailable at the normal Git Bash path;
use this persistent versioned PowerShell/Python-readable ledger instead. No
claim that the helper executed or that commits exist for pre-existing work.

Pre-flight: Task1 data-access interface is used by main evaluation; Tasks2/3
must be synthetic only and must reject market reads rather than obtain a
synthetic-purpose exception for market paths. Task2/3 preserve original pairs
and immutable old recipes. Final artifacts/normalizer verification is required
even if all training steps complete.

Ruling: evaluate.py is present in the old v4.8 source manifest. Archive its exact
pre-change bytes and SHA256 before adding the new mandatory access gate; keep
the old manifest unchanged and explicitly record current-source drift. An old
v4.8 source check should detect this change, not be bypassed. Models, historical
results and their original source bytes are preserved. This reconciles the
plan's guarded main evaluator with reproducible historical evidence.

Review packets R1-R5 assigned to recovery_review_backlog; no completion claimed.

Setup update: Git Bash was located at D:/Programe file/Git/bin/bash.exe;
the sdd-workspace helper ran successfully. This versioned ledger remains the
canonical scientific progress record; the helper workspace links to it.
Baseline374 tests passed in94.614s before the implementation.
Task1 nine new gate tests failed on missing interface, then passed in0.092s.
Pre-change evaluator SHA256 ed39f61aff937338dcc1234c32ff45bcdee079d89c78d74acefd7415d6510be3.
Root README and evaluator originals preserved under baseline/; no old manifest edited.

2026-10-08: R1-R5 independent scoped reviews completed, including added pilot
capture/derived-ledger checks. See review_closure.md and original/supplemental
verification receipts; no full upstream raw calibration or external execution
authentication claim. User already authorized retry; no reviews skipped.

Task1 complete at planned scope: fail-closed gate, corrected launch guidance,
nine tests and review closure. Only main evaluator/new runners guarded; legacy
scripts remain outside enforcement. Native OS access is not sandboxed.

Task2 complete: accepted_run48cells/144clones, replay48cells/144clones,32hashes;
nine focused tests, independent source/accepted-hash review. Preserved initial
and intermediate runs because review found missing telemetry/verifier coverage.
Original weights/Adam untouched. Added fixes followed red-green tests.

Task3 implemented, not yet launched. Twelve focused tests pass. Prelaunch review
identified incomplete-verification promotion, saved-data budget and interruption
evidence gaps; fixes preserve partial data and deny pass until all checks finish.
Final full suite and review closure in progress.

Task3 launch2026-10-08: final404tests passed55.171s; all prelaunch review findings
closed. Running exact registered9cell synthetic study (589,824transitions total,
6hactive cap,5h/20mincooling). No market outcome reads or production training.

Operational interruption: two seed42signal models finished and numerically
replayed. File replacement of budget.json raised Windows PermissionError during
custom_null_seed42zero-step evaluation; no third-cell training occurred.
51originalfiles plus exact source/tests/protocol snapshots preserved. Added
bounded local atomicwriter retry and10s telemetrythrottle (clockstillcheckedat
everyboundary), explicit freshfolder recovery of two verifiedcompletecells only.
Prior314.51233379985206seconds counttoward original6hcap. No modelrecipechange,
completedcell retraining, partialoptimizerresume or budgetextension.
Two new regressions failed then passed;14focusedtests pass2.517s. Fullsuiteand
recovery review are running before the sevenremainingcells can start.

Recovery launch:406tests passed51.396s,14focusedpass2.517s; bounded independent
source review closed. Explicit recovered_run reuses two exact final pairs and
trains seven remaining cells. Initial51file hashes checked unchanged. Monitor
append-only recovery_run.log; avoid holding actively replaced JSON open.

Task3 training/numerical closure2026-10-08: all9cells at65,536transitions,
589,824total.36checkpointpairs/193artifacthashes verified by CLI without extra
inference. Active1447.326555seconds including initial314.512333seconds. All
three flatseeds pass; custom42passes/custom43and44fail; nullcontrols valid.
Fullstudy gateFAIL scientifically, integrity verified. Recovery process exit0.
No new markettraining. Final independent saved-array receipt is being completed;
its duration is included separately before final report publication.

Ruling: preserve the approved plan and historical review manifests unchanged;
this execution ledger records completion instead of rewriting pinned checklist
bytes. Keep the helper workspace and uncommitted scientific artifacts while
no git integration was requested; no claim that isolated commits exist.

Final closure: independent saved-array verification completed9cells/36pairs/
193hashes in1.168733seconds; combined1448.495288active seconds (~24.14minutes)
within original6hcap. Tasks1–3 scoped independent review closed without important
remaining findings. Final code suite406pass; no implementation changes after
that suite. Final report and next_study_boundary.md retain the failed custom
seeds and prohibit automatic layer/optimizer/budget sweeps or marketpromotion.
v4.74document verifier rechecked6docs/118links and34preservedv4.73hashes.
This finite recovery package is complete. The next frozen-checkpoint mechanism
diagnostic is proposed, not implemented or secretly running. No user-run
training command is required now.
