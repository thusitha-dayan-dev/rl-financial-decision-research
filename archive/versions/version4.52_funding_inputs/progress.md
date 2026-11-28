# Implementation ledger — v4.51 comparison_design.md

User authorized implementation and bounded run. Reuse established workspace;
all changes isolated to new experiment/test/version/report files. Preserve
existing uncommitted work and pinned parent sources/artifacts.
Tasks: causal features and tests; matched runner/replay; full tests/review;
single54-fit market comparison; replay/report and independent result review.
Shared interfaces: exact v4.50 stage arrays and baseline outputs. Persist all
arm thresholds before outer-stage access. Full target shuffle differs from
the earlier funding-only shuffle and must be labeled explicitly.

Pre-run implementation complete: missing-module tests failed before code;
6 focused tests now pass, including full synthetic parent/new runner chain,
baseline metric parity, causal outer access, future-prefix and tamper checks.
Full suite:274 tests passed. Initial screen fixture changed one of three
fold MSEs but expected the pooled MSE to lose; corrected fixture to change
all three folds, consistent with the frozen pooled screen. No screen change.
All27 real stage memberships have finite, known, non-stale funding inputs.
Recursive pins pass. No duplicate training or collector process; ample disk.
Review pending; no new market fits yet.

Review correction: parent outer result payloads read before new decisions,
although they had no threshold dependency. Added failing ordering guard for
both parent result paths, then moved parity loading/comparison after all
decisions. Added pinned structural-only topology. Six focused/274 full tests
pass; reviewer independently checked topology and pins before fitting.

Single registered run complete:54 new fits,24.45s fit+initial replay. Final
replay verifies354 output hashes,54 baseline pipeline loads and18 baseline
rows,144 ledgers,54 coefficient checks,458771 cash-slice labels. Report exact.
All3 screens fail. Preserve improvements but close this exact recipe; no
further fits, new data or PPO run launched. Post-run independent review completed: 36 prediction-error cases, 144 cost decompositions, 12 pooled rows, 54 deltas and all3 screens reconcile; no blockers.
