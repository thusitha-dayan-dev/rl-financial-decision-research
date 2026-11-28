# v4.22 fee-inclusive crossing sensitivity

The purpose is to isolate sensitivity to the execution-price assumptions while
retaining the user's maker 0.02% / taker 0.05% fees and historical funding.
This replays existing v4.18 threshold-zero actions, not a new PPO model or a
newly selected trading strategy. All folds are previously examined TRAIN data.

## Completed decision

Accepted run `20261001T181126Z` completed all 60 cases. No real model/factor
combination passed the positive-every-fold descriptive screen. Fees and
historical funding remain in every row below; only spread/slippage change.

| Signal | Crossing | Fold 1 return | Fold 2 return | Fold 3 return |
|---|---|---:|---:|---:|
| Ridge current60 | Native 1x | -9.9253% | -8.3309% | -8.5338% |
| Ridge current60 | Zero | -1.2357% | -2.2879% | -0.5614% |
| Tree combined301 | Native 1x | -8.9756% | -12.3176% | -5.6033% |
| Tree combined301 | Zero | +1.4083% | -5.9226% | +0.9730% |

Crossing assumptions materially affect results, but reducing them alone does
not make these frozen signals consistently profitable. Ridge remains negative
in every fold even at zero crossing; Tree fails the middle fold. Neither an
order-book feature deficit nor a reward arithmetic bug is established by this
study. It also does not establish that no better model could learn an edge.

Next research question: recompute fee-inclusive labels under a declared
optimistic crossing assumption and refit the unchanged simple predictors with
purged TRAIN folds and shuffled controls. This distinguishes poor learnability
under the old cost labels from insufficient stable net edge. Do not replace
production costs or launch another 2M PPO batch from these results. This next
refit is a proposed diagnostic; it has not been run in v4.22.

Verification: all 126 completion artifact hashes checked; all 60 trade ledgers,
curves, drawdowns and fold boundaries reconciled; 12 native curves exactly
match v4.18. Maximum per-trade raw/executed accounting residual was $0.000382,
below the $0.01 tolerance. Full suite: 142 tests passed. Independent code review
completed and the direct dependency fingerprint finding corrected. Accepted
run elapsed 279.44 seconds after initial source verification. No holdout use.

The preceding 24-hour collection and quote-delay findings are in
`../version4.21_quote_delay/README.md`. No command is required from the user to
finish either analysis. The command below reproduces this completed study;
it does not launch the proposed label-refit diagnostic.

## Attempts

- `20261001T180850Z`: interrupted and preserved after code review identified a
  missing direct-dependency fingerprint. Its partial results are provisional.
- `20261001T181126Z`: corrected attempt; consult its status.json and
  completion.json for verified completion. Scenarios were unchanged.

Crossing multipliers are fixed at 0, 0.1, 0.25, 0.5 and 1. Both current60 Ridge
and combined301 Tree use matched shuffled controls. All 60 replays retain the
native entry/exit rules and re-execute quantities, stops, eligibility and equity.
The 1x curves and portfolio metrics must exactly match v4.18 saved baselines.
Trade PnL, final equity, drawdown and raw-price cost identities must reconcile.

## Interpretation

Zero crossing is an optimistic execution assumption, **not a mathematical
upper bound on portfolio return**: removing friction changes the trading path.
Fractional multipliers scale the original ATR/stop/gap adjustments as well as
base spread/slippage. They are sensitivity scenarios, not calibration to the
single-day order-book sample, and no best factor is selected for production.

Signals were fitted under the original native costs; none are refitted here.
Therefore the test answers what happens to those existing signals when replay
costs change. It does not test every signal that could be learned after relabeling.
Folds and controls have already been examined; passing a descriptive screen
would not establish out-of-sample profitability. The shuffled controls are one
realization per arm/fold, not a statistical null distribution.

The environment also assumes maker-like take-profit fills without queue/fill
verification. The order-book study measured displayed liquidity, not these
fills. Fee rates are user reported rather than authenticated historical tiers.

## Reproduction

`python experiments/fee_crossing_sensitivity.py run`

Each execution creates a new timestamped directory and preserves earlier
attempts. Do not rerun merely to obtain a more favorable result. The script
does not retrain, collect new data, trade or use the validation/test sets.

The follow-up question, if these fixed signals fail even at zero crossing, is
whether current features can learn a stable fee-inclusive edge with labels
recomputed under an explicitly optimistic execution assumption. Such a refit
would be a new diagnostic with a preregistered TRAIN-only protocol, retaining
the untouched holdout. No new long PPO batch is justified by this replay alone.
