# v4.23 cost-label refit

## Completed result — 2026-10-02 Asia/Colombo

Run 20261001T183054Z completed: 24 fitted models, 48 portfolio replays; elapsed 293.08 seconds before final verification/reporting. All real model/fold cases were negative under both matched and native execution. No descriptive screen passed.

| Labels and matched execution crossing | Model | Fold 1 % | Fold 2 % | Fold 3 % |
|---|---|---:|---:|---:|
| 0x | ridge | -2.8537 | -10.0987 | -0.5518 |
| 0x | combined301_tree | -7.8004 | -6.1782 | -4.1621 |
| 0.1x | ridge | -4.1977 | -10.3105 | -0.4681 |
| 0.1x | combined301_tree | -7.0570 | -5.4832 | -2.6499 |

Fee-inclusive optimistic relabeling did not solve the tested signal-learning problem. At zero crossing, both real models even had worse compounded returns than their matched shuffled controls. At 0.1x the Tree beat its shuffled control in compound return, but lost in all three folds; that is not a trading edge.

Compared with frozen v4.18 signals at matched costs, refitting generally worsened results. The zero-crossing Ridge third fold changed from -0.5614% to -0.5518%, a tiny improvement amid much larger losses elsewhere. This does not support another large PPO batch with unchanged features/entry-exit design.

Changing costs changed 949/2828 exit pairs at 0x and 868/2828 at 0.1x. However, the actual purged fit membership was exactly the same as native in all three folds: 1555, 1978, 2403 paired examples. The observed result therefore is not explained by a changed training-row selection in this run. Different targets include cost-driven exit/holding changes; it is not a pure subtraction of fees from a fixed payoff.

## What this establishes and what it does not

The tests reject the narrow proposed remedy: simply lower crossing assumptions, regenerate native-exit labels and refit these unchanged predictors. They do not demonstrate a new reward arithmetic bug, prove that order-book features are necessary, or prove that no other strategy can learn an edge. Production assumptions may still be conservative for ordinary quotes, while actual fills and stress execution remain uncalibrated.

The evidence now points to investigating the relationship among targets, available features and the entry/exit design, rather than repeatedly changing PPO entropy or increasing training steps. A useful next bounded question is whether the current features predict fixed-horizon gross price movement (e.g. predeclared 4/16/48 bars) before applying the native stop/trailing logic, using purged TRAIN folds and matched shuffled controls. If that fails too, features/data or strategy design need reconsideration; if it works, fee-inclusive implementability and exits need testing. This is the proposed next diagnostic, not an implemented or completed experiment. Do not choose the best horizon after seeing results and call it validated.

## Verification completed

- Full suite: 144 tests passed before execution.
- Independent code review completed; parent-report write issue corrected before starting.
- 24 saved models reloaded; predictions and actions reproduced exactly.
- 48 portfolios checked for curves, drawdowns, trade/action boundaries, ledger and raw/executed cost identities.
- 156 completed artifact hashes independently checked; all 8 screens recomputed and fail.
- Source/data/runtime and parent fingerprints verified. No production training recipe or holdout evaluation changed.

No command is needed from the user to finish this study. Verification and reproduction commands below are for audit/repeatability only. The collection heartbeat remains paused.


Accepted protocol: docs/superpowers/plans/2026-10-01-cost-label-refit.md.
Run directory: 20261001T183054Z. Consult status.json for completion; do not
interpret this file as a completion marker while execution is active.

This is a bounded TRAIN diagnostic with 24 newly fitted supervised models and
48 portfolio replays. Labels are regenerated at 0x and 0.1x native crossing;
maker 0.02%, taker 0.05% and historical funding remain active. Each fitted model
is replayed at its label cost and the native 1x execution cost. Features,
hyperparameters and the zero threshold remain fixed. No PPO batch is running.

All folds are previously studied TRAIN intervals. Scenario-specific long AND
short exit endpoints strictly precede the start of each scoring fold. Changed
labels may change purge membership; results record native and new fit counts.
No threshold, feature or favorable execution factor is selected after results.

Verification includes parent artifact fingerprints, all direct code dependencies,
TRAIN data/runtime hashes, raw/executed cost accounting, ledger reconciliation,
trade/action boundaries, curve/drawdown arithmetic, model save/reload and exact
prediction reproduction. Existing production configuration and collector sources
are unchanged. No validation/test evaluation or live orders.

Code review before execution found an inherited verification call that rewrote
the parent verification report. It was replaced by existing-recipe comparison
and read-only artifact checks before the run. Active stdout remains outside
hashed output artifacts. Full pre-run suite: 144 tests passed.

To verify a completed run:

`python experiments/cost_label_refit.py verify --out versions/version4.23_cost_label_refit/20261001T183054Z`

To reproduce in a fresh preserved timestamped directory:

`python experiments/cost_label_refit.py run`

Repeated execution is not needed merely to obtain a more favorable answer.
The zero-crossing case is optimistic, not a mathematical upper bound on return.
A positive result would motivate confirmation, not establish profitability;
a negative result cannot prove that every alternative model must fail.
