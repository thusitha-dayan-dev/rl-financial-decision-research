# Follow-up disposition: findings resolved

Scoped follow-up reviewed the corrected runner and tests. Both important findings and both smaller verification gaps are resolved. No remaining critical or important defect was found in this follow-up. The earlier review below is retained as history; its prelaunch blocking assessment is superseded by this disposition.

- Independent transition reconstruction now checks action-driven openings, occupied ignored actions, direction, quantity, four-step closure, terminal settlement, fee/funding/PnL/cash, wins, and counters. The contradictory all-HOLD ledger, shifted actions, and swapped directions are rejected.
- Training checks the budget at each vector step and optimizer pre/post boundary, and the hooks are actually installed around learn. An expired-budget probe raises at all three boundary methods. Final source validation is also timed.
- All 18 reference NPZ artifacts are required, and the directly imported budget helper is source-pinned.

Follow-up validation: 13 permitted unit tests passed (the saved-model reload test was excluded). Three additional randomized 4,096-transition synthetic traces passed the independent validator; they exercised 912/929/926 closed trades and 1,813/1,825/1,794 ignored actions for seeds 42/43/44. Three expired-budget boundary probes stopped as expected. No training, saved-model loading, or market-data access occurred. This is scoped review closure, not a claim about the pending full-suite run or eventual learning outcome.

---
# Economic control prelaunch review

Review scope: `protocol.md`, synthetic fixture, runner, and the two requested test files, plus directly reused normalization, architecture, budget, and source-pin helpers. No training, saved-model loading, or market-data access was performed. Source, tests, and protocol were not edited.

**Assessment: fix the two important findings below before launch.** No critical accounting or policy-observation causality defect was found in the inspected fixture.

## Important findings

1. **Enforce the registered training budget at vector-step and optimizer boundaries.** `experiments/economic_learning_gate.py:127-132` only checks the budget at rollout start and training end; `_on_step` never checks it. The optimizer post-hook at lines 189-190 only counts updates. If the limit expires immediately after a rollout-start check, the runner can execute all 128 vector steps plus up to 16 optimizer steps before its next check. That exceeds the registered single-operation overshoot and the explicitly promised vector-step/optimizer-update boundaries. A synthetic callback with an always-exhausted budget still returned `True` from `_on_step`. Add checks at each training vector step and before/after optimizer updates, retaining interruption artifacts and incomplete status. Exercise this with a fake clock rather than a training run.

2. **Verify causal action/state transitions, not only aggregate ledger identities.** `experiments/economic_learning_gate.py:31-55` checks legal action values, accounting identities, drawdown, and final settlement counts, but never connects actions to positions, entries, closures, ignored actions, or their costs. Replacing every action in the seed-42 deterministic signal-reference arrays with HOLD still passes `summarize`, claiming 119 closed trades and 333.3024238 USDT net while reporting action counts `[4096, 0, 0]`. Therefore the final saved-ledger check at lines 217-220 cannot establish the registered action/state alignment, and model reload merely repeats the same simulator/collector behavior. Independently reconstruct transitions from actions and saved midprices (or independently replay and compare the ledger with known seeds), including accepted/ignored entries, direction, four-transition expiry, terminal settlement, fee/funding increments, and counters. Add negative tests for all-HOLD profitable ledgers and action shifts/direction substitutions.

## Smaller verification gaps

- `verify` requires model/zero/final artifacts but does not require the 18 reference NPZ filenames (`economic_learning_gate.py:143-148`). A completion manifest omitting these can still claim the fixed 42-ledger verification receipt. Require the registered reference filenames as part of the artifact topology.
- `pins()` does not include the directly imported `experiments/checkpoint_path_probe.py`, which supplies `checked`. The inspected `gate.pins()` dependency chain also does not include that file. Pin this budget-critical helper so changes are detected by the advertised source/runtime drift checks.

## What checked out

- Three unmasked actions; occupied LONG/SHORT are counted and ignored; flat entries remain accepted even at unprofitable times.
- Cue precedes the phase-4 jump; signal/null share exogenous path/noise RNG usage; null visible cues are independent. Policy observations contain no future prices/labels, and references use only the visible cue.
- Entry/exit adverse execution, fee notionals, signed funding, realized/unrealized accounting, four-transition expiry, true-end settlement, and unsettled truncation are consistent with the stated synthetic setup. Raw log rewards telescope.
- Flat recurrent architecture and PPO hyperparameters reuse the declared parent recipe. Evaluation freezes/copied normalization, restores RNG/mode, uses separate deterministic/sampled paths, and numerically replays final pairs within the runner.
- Gate requires all six cells and all three signal seeds, positive signal returns/capture/trade count/drawdown thresholds, and nonpositive null returns. Failed learning remains a valid completed synthetic experiment, not a passing gate.
- No production or market-data behavior is added by these files. This review supports only the synthetic engineering control, not profitability claims.

## Validation evidence

Ran 11 tests successfully: all eight `tests.test_economic_control` tests and runner tests `test_literal_references_and_accounting`, `test_gate_cannot_promote_missing_seed_or_zero_trades`, and `test_manifest_and_incomplete_verification_fail_closed`. Deliberately did not run the saved-model reload test, consistent with review instructions. Ran two additional in-memory synthetic probes confirming the action-alignment and budget findings above.


## Postrun independent review (2026-10-08)

The independent verifier was executed exactly once after all six cells completed. `independent_review.json` records successful integrity verification of all 18 reference ledgers, 12 final policy ledgers, six model/normalizer pair hashes, required artifact membership, completion hashes, matched exogenous paths, and row/metric reconciliation. Its own NumPy calculations checked cash/equity/net identities, reward telescoping, drawdown, reference capture, and gate outcomes without importing the experiment runner. The independently derived gate agrees: signal seeds 42, 43, and 44 all fail; the null control is valid; the study is complete and the learning gate does not pass.

The receipt uses the larger of runner status/results active times: 1779.0097557001282 seconds. Independent verification added 0.47323210001923144 seconds, for 1779.4829886001535 seconds combined, below the registered 7200-second cap. The verifier source SHA-256 is `0a6b5e415ce2a939c13311c17c4bfe545ca6dc6f09bd9d950a75b0cfd2ef0e9a`. No models were deserialized, no inference or training ran, and no market rows were read. Zero-step ledgers were hashed rather than independently summarized; causal action/state reconstruction remains covered by the completed runner and its reviewed validator.

Scientific interpretation is supported: this fixed recipe and transition budget failed the known economic signal gate; tiny positive deterministic results with one or two trades are insufficient support. This does not establish lack of real-market edge, a production optimizer/reward bug, general PPO inability, or a causal effect of having three actions. Cue exposure is substantially sparser than in the immediate-cue control.

One wording qualification was sent to the coordinator: sampled and deterministic policies use different registered episode sets, so the lower observed sampled means should not be described as a controlled causal effect of action sampling alone. The proposed phase-zero entry-eligibility comparison is a defensible separately registered intervention retaining all three actions, including entries on NONE blocks. Its possible effects on off-clock costs, cue-time position blocking, and effective decision share remain coupled. No next comparison was implemented or launched during this review.

Coordinator disposition: the qualification is applied explicitly in
conclusion.md and the report generator. Original outcome/recipe files remain
unchanged. No independent review was skipped after the service interruption;
the saved single-execution receipt and returned postrun review close this scope.
