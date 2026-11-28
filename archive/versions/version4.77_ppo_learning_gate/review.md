# Independent pre-launch learning-gate review

Scope: `experiments/ppo_learning_gate.py`, its focused tests and v4.77 protocol,
against Task 3 of the research-recovery plan. Reviewed 2026-10-07 using source,
installed SB3 callback ordering and small synthetic evaluations. No full learning
run, raw market data, protected outcomes, collector or production checkpoint was
used. The reviewer made no implementation edits.

## Findings before launch

1. **P1 — incomplete verification can produce a full receipt.** The initial
   `verify_gate` only compared `learning_screen(rows)` with the recorded screen;
   an incomplete, consistently recorded result could still produce the hardcoded
   `verified_cells=9, checkpoint_pairs=36` receipt. Require exact nine-cell,
   65,536-step, numerically verified topology and derive reported counts from
   validated artifacts. A scientific gate failure remains a complete valid
   experiment; incomplete integrity must not be accepted.

2. **P1 — promotion rows are not reconciled with saved final metrics.** Initial
   verification independently recomputed evaluation arrays but never connected
   final accuracy, target probability and sampled accuracy to the summary rows
   passed to `learning_screen`. Reconcile every final summary field and matching
   pair identity before accepting the final screen, with a regression that alters
   a promotion row while leaving checkpoint metrics unchanged.

3. **P2 — budget stops lose current progress evidence.** Initially a stop between
   registered checkpoints discards the current model and records no current-cell
   step or optimizer-step count. Evaluation interruption loses all completed
   vector-step arrays. Final checkpoint evaluation interruption is labeled
   `incomplete_budget` because the outer phase remains training, even though final
   training finished. Preserve current cell/actual steps/update counts, partial
   evaluation output and bounded overshoot. Fully trained cells with unfinished
   evaluation/replay must be `incomplete_verification` and cannot pass.

4. **P2 — saved-array numerical verification is outside the active budget.** The
   initial CLI verifier performs arithmetic for all saved checkpoint evaluations
   without the six-hour clock, despite the plan including verification work.
   Complete that arithmetic under the shared active clock before final completion,
   or account for remaining clock time explicitly. Only cheap hashes/status
   closure is allowed after the cap.

These findings were sent to the coordinator before launch. This initial receipt
does not authorize launch until the important findings have been resolved and
the corrected source has been checked.

## Checks that support the design

- Installed `OnPolicyAlgorithm.learn` calls `train()` before the next
  `collect_rollouts` callback; `on_training_end` follows the final `train()`.
  Thus `_on_rollout_start` checkpoints at 16,384/32,768 and final training-end
  checkpoint at 65,536 occur after completed updates. The zero-step checkpoint
  and cue oracle run before the first optimizer update.
- `Progress._on_step` hashes installed collector `obs_tensor`, the normalized
  pre-action input. Generated observation streams do not depend on sampled
  actions or null labels, so same-seed input hashes are meaningful across arms.
- Evaluation uses separate fixed deterministic and sampled streams, an independent
  sampling RNG, fresh recurrent states and correct per-environment episode flags.
  Inputs carry cues but no hidden null targets. Oracle checks cover cue removal,
  permutation, target/reward alignment and episode resets. Null bounds apply to
  both policy evaluations as well as cue predictability.
- Evaluation copies both RMS objects into a separate environment, freezes updates
  and reward normalization, restores global Python/NumPy/Torch RNG state and policy
  mode, and checks original RMS digests. It does not act on the training environment
  or replace its LSTM/observation state.
- Recipes pin inherited architecture/normalization source and package versions;
  hyperparameters are explicitly compared against the frozen recipe. Model and
  normalizer pairs are saved together. Final pair hashes precede deserialization
  and numerical replay is part of the running active clock.
- Cooling subtracts actual rest from active elapsed time. Fitting checks at
  completed update boundaries; evaluation checks at vector-step boundaries.
  Locking, fresh-directory refusal and lack of automatic resume avoid duplicate
  or silently reset jobs. No market reader is in the runner's execution path.

## Validation status

The original eight focused tests passed independently, including the small
evaluation with parquet/CSV readers forbidden. This test run overlapped the
coordinator adding two red regressions for findings 1–2, so the full ten-test
snapshot correctly failed on the then-missing `require_complete` and
`reconcile_final` helpers. This is not recorded as a green corrected suite.
Full training has not been run by this reviewer. Final source hashes and the
post-correction disposition will be appended after review of the completed fixes.

## 2026-10-08 follow-up

Findings 1–4 above are resolved in the inspected implementation. The complete
topology guard and final-row reconciliation are wired into verification. Exact
evaluation array shapes and all checkpoint pair hashes are checked by
`verify_metrics` within the run's shared clock. CLI verification checks hashes
and the completed numerical receipt without repeating numerical work. Budget
interruption saves completed evaluation steps, current model/normalizer and
actual step/Adam counts, and distinguishes fully trained unfinished verification.
The protocol explicitly bounds saved-array checking by one checkpoint-file unit.
All eleven focused tests passed independently in 2.711 seconds.

One further **P1** was found before launch: the initial revised `run_gate` wrote
`results.json` with the passing nine-row screen before calling `verify_metrics`.
A timeout in that last shared-budget verification therefore left a passing
provisional result and returned screen alongside `incomplete_verification` status.
Study promotion must remain false until that verification finishes; incomplete
closure must replace provisional results. This was reported immediately, and a
passing-nine-cell/verification-timeout regression is required for closure.

## Final pre-launch disposition — 2026-10-08

The final P1 is closed. `finalize_study` first writes
`study_verification_complete=false` and a nonpassing/unverified screen, calls
shared-clock `verify_metrics`, and only then writes a verified study result.
Budget-exception closure also replaces `results.json` with an incomplete,
nonpassing result. CLI verification requires the completed study-verification
flag. The new regression supplies nine passing cell rows, injects a numerical
verification timeout, and checks that the persisted screen and study flag remain
false. Its source and green focused log were inspected: 12 tests passed in
2.432 seconds. No additional numeric run was performed for this last small fix.

No important findings remain in this scoped source review. The registered
synthetic study may proceed after the coordinator's required final suite passes,
within its existing six-active-hour limit, declared endpoints and cooling rule.
This is a pre-launch code-review disposition, not a finding that the learning
gate passes, a guarantee of completion within the budget, or permission to extend
the budget. Final artifacts and scientific results remain to be produced and
verified by the run.

Final reviewed SHA256 values:

| File | SHA256 |
|---|---|
| experiments/ppo_learning_gate.py | f9f78271f707aa8de870aec276f1bf820c59a4a770a2002045a756fb0e95a4a2 |
| tests/test_ppo_learning_gate.py | 2b84f4147a8a21f33fe4d44eaec3f5f53d5b74b284e80d82743d3bd19c5e1a1d |
| versions/version4.77_ppo_learning_gate/protocol.md | 40769bafe240d04c3b9c3d6332a2eea7a97a0fa4ec0987b356f6f7c0124b9036 |

The earlier full-suite log records 403 tests passing in 57.867 seconds before
the final regression was added. The coordinator is running the required final
suite; this receipt does not prematurely claim that pending result.

## Operational recovery review — 2026-10-08

The initial run failed with Windows sharing/replace denial after two completed
seed42 signal cells, during the null cell's zero-step evaluation. Reviewed the
bounded recovery patch without running training, inference or numeric replay.
The local atomic writer retries PermissionError at most ten times; budget
telemetry replacement is throttled, but elapsed-time checks still occur at every
boundary. Parent helpers remain unchanged.

The recovery command refuses an existing output folder, verifies all 51 snapshot
hashes and archived original source hashes, requires the original scientific
recipe, copies only the two completed/verified seed42 signal cells, and replays
their final pairs under the active clock. It skips those exact cells and starts
the remaining seven at their original seeds. Prior 314.51233379985206 active
seconds are carried into both the six-hour cap and five-hour cooling calculation.
The initial output is preserved. Snapshot and independent verifier hashes are
included in the new source pins. No important recovery-source finding remains;
the required full suite must pass before recovery launch.

The recovery focused log reports 14 tests passing in 2.517 seconds, including
transient replace denial and recovery membership/prior-clock tests. This review
inspected their source and recorded output, without another numerical rerun.

Recovery source SHA256:
`deed5bfbedef3aed99fb4e6a1c39673e93efd84384901af90e3c8f7d5f62eb11`;
tests: `64a55472dc66f4adcc81626a579dcd960043b2e9057d7628996819a1bebf2e90`;
protocol: `4b5d0f36367f5118a7ceb345989d17bcf5f87243a4e322a5080434122b94052d`;
failed-run snapshot: `247927947674a757bb5c1e766cf6a054bb17981825c451acdad2f3588e5e44b4`;
independent verifier: `1d959a65be4735393588a8b1374766bea02539a72f42db45ab56a68a669921f6`.

Final independent saved-array verification is prepared but not yet executed.
Its duration must count toward the same active cap and be recorded with the
final report. It checks saved arithmetic/membership/hashes without loading model
contents; it cannot independently reconstruct full 77-feature input hashes from
the saved cue subset. No full-study completion or gate result is asserted here.

## Final saved-output review — 2026-10-08

Executed the registered independent verifier exactly once through
`scratch/v477_timed_verify.py` after all nine cells and the runner's numerical
checks completed. It passed for **9 cells, 36 checkpoint pairs and 193 completion
artifact hashes**. Receipts are `independent_verification.json` and
`independent_timing.json` in this folder. No model deserialization, inference,
training, raw market access or protected-outcome access occurred in this review.

Independent calculations checked exact cell/endpoint membership, all evaluation
array shapes, valid action/target classes, probability normalization and
finiteness, deterministic argmax actions, episode-start flags, cue oracles,
reward alignment, counts/confusions, target probabilities, entropy and derived
immediate reward. Final promotion rows reconcile with independently recomputed
saved metrics. All 36 model/normalizer pair hashes match; same-seed training
input hashes agree across all three arms. Required artifact membership and all
193 completion hashes match. Original-model inference/reload reproducibility
remains the runner's separately completed verification scope; the independent
review hashes those contents without loading them. Full 77-feature observation
hashes cannot be regenerated from saved cue subsets, so only their cross-arm
equality is independently checked.

The runner used **1447.3265551999211 active seconds**, including the original
failed process and subsequent recovery/replay. Independent verification used
**1.168733200058341 seconds**, giving **1448.4952883999795 combined active
seconds**, below the original 21,600-second cap. There was no new budget or
numeric verification rerun. The recovery full-suite log records **406 tests
passing in 51.396 seconds**; its 14-test focused log passed in 2.517 seconds.

The independent gate calculation agrees with the saved result: the study is
complete and verified, the null control is valid, flat passes all three signal
seeds, custom passes only seed42, and the registered full gate **fails**. Custom
seed43 accuracy/probability are 0.78204345703125/0.6979751586914062;
seed44 values are 0.80914306640625/0.7165362238883972. These failures are preserved,
not removed by checkpoint or seed selection.

Reviewed `scratch/v477_report.py` and `next_study_boundary.md` against that actual
outcome and the preserved v4.37/v4.76 conclusions. Their recommendation stays
within the evidence: investigate custom representation/optimization reliability
under a separate fixed protocol, with the passed flat arm as reference. The gap
does not identify dropout, critic interference, clipping or another particular
component as causal. Prior direct-label learning argues against a hard encoding
or disconnected-gradient conclusion; local cloned Adam displacements do not
choose a learning intervention. None of these synthetic results establishes
profitable trading or permits production/protected-data promotion.

**Final disposition:** no important findings remain in the reviewed Tasks 1–3
scope. Task 1's access-control/source-preservation review and Task 2's corrected
source/accepted-artifact review are closed in
`../version4.75_research_access/code_review.md`; those checks were not needlessly
rerun. This closes the immediate work-package review, not an exhaustive audit of
legacy entry points, all possible optimizer behavior, or market generalization.
