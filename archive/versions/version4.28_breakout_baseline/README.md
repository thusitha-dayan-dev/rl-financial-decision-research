# v4.28 fixed breakout hypothesis — completed

Accepted run: `20261002T035459Z`, completed 2026-10-02 Asia/Colombo.
The authorized baseline was implemented, run and verified. No user command,
new PPO training or live trade is required. Production and holdouts are untouched.

## Decision

The primary volume-confirmed 24h breakout rule fails the prespecified screen.
Its unfiltered channel ablation has identical executed trades and also fails.
Both have two losing folds and one winning fold. Low-cost pooled PnL is positive,
but higher crossing costs turn it negative, and the low-cost aggregate does not
exceed the descriptive 95th percentile of matched direction permutations.
This is not a validated candidate for RL training, deployment or holdout promotion.

Unlike another model-setting change, this tests a specific economic hypothesis:
a break of the prior day's range accompanied by above-normal volume continues
over the next day. The broader momentum finding in Liu and Tsyvinski motivates
testing direction, but does not validate these particular rules or costs:
[Risks and Returns of Cryptocurrency](https://www.nber.org/papers/w24877).

## Primary results

All values below are **mean bps per executed trade**, with fixed raw-entry
notional. They are not portfolio return percentages. One bp = 0.01 percentage
points of that fixed trade notional. Fees are 0.05% per executed leg throughout.

| TRAIN period | Trades | Long / short | Gross | Net at 1 bp crossing/side | Net at 5 bps crossing/side |
|---|---:|---|---:|---:|---:|
| 2022-02-26 to 2022-09-22 | 136 | 64 / 72 | +12.0830 | -0.3234 | -8.3147 |
| 2022-09-22 to 2023-04-17 | 117 | 62 / 55 | +39.3298 | +26.9364 | +18.9206 |
| 2023-04-17 to 2023-11-11 | 117 | 60 / 57 | -0.5468 | -12.5462 | -20.5541 |
| Pooled | 370 | 186 / 184 | — | +4.4315 | -3.5728 |

Crossing values are hypotheses, not calibrated historical fills. The pooled
positive low-cost result must not obscure the two losing periods. Fold 3 has
negative gross performance before fees, crossing and funding, so costs alone
do not explain its failure. This says nothing conclusive about the original
PPO's specific failure mechanism.

Primary constant-notional net sum is +1639.657 bps at 1 bp crossing; matched
always-long is -987.313, always-short -7897.420 and reversed direction -10524.390.
The 100 matched, per-fold direction-count-preserving permutations have aggregate
95th percentile +4471.908, above the signal. This is a descriptive comparison,
not a formal p-value or exchangeability claim. At 5 bps crossing the signal's
net sum is -1321.920 bps; all-fold positivity fails under both cost assumptions.

## Volume filter diagnosis

The two recipes are not independent discoveries. Across all TRAIN candles there
are 3294 channel signals; requiring current volume above the preceding 96-bar
median removes only 12. Eleven removed signals precede the outer scoring
periods. The one removed signal within a scoring fold does not create a trade
under the busy/flat schedule. Thus the recipes execute identical 370 trades.

A separate scalar check of all 370 scheduled entries confirmed strict prior
channel breakouts and the volume condition. Minimum selected current/prior
median-volume ratios by fold are 1.1725, 1.3375 and 1.3509. The filter is simply
non-discriminating for these executed entries; equal results are not evidence
that the code ignored it. This does not establish that volume data in general
is useless or that stricter filters would succeed. No filter was retuned.

## Scope and verification

- Fixed 96-bar channel, fixed 96-bar holding time, 15-minute delayed close entry.
  Decisions occur only while flat; entries and exits remain within each fold.
- TRAIN only, same three chronological outer periods as the prior diagnostics.
  These periods have been repeatedly examined and are not untouched holdouts.
- No model fitting, hyperparameter search, leverage, compounding, account
  drawdown, intratrade stop or guaranteed fill assumption.
- Exact protocol pinned before outcomes in `protocol.md`; new sources/tests,
  prior artifact fingerprints, TRAIN data and runtime pinned in manifest.
- 164 full-suite tests passed. Six new tests cover causal shifted signals,
  strict comparisons, mirrored shorts, future independence, busy scheduling,
  boundaries, empty cases, controls and rejection of weak folds.
- Fresh verification reproduced signals, schedules, all cost components,
  metrics and screens for 1260 recipe/cost/fold/control cases. These are replay
  cases, not 1260 independent market observations or models.
- 744 independently calculated scalar cash-ledger entries agreed, using direct
  historical funding slices; all 23 completion artifact hashes verified.
- Separate scalar channel/volume checks covered every scheduled entry.
  Counts and exact fold timestamps are in `completion_review.json`.
- Self-review completed; no independent agent review was performed this turn.
- Run elapsed 11.20 seconds before final verification; cooling was not due.

Full results and matched controls: `20261002T035459Z/results.json`.
Readable table and screens: `20261002T035459Z/report.md`.

## Next step boundary

This hypothesis is not promoted. Stop this experiment rather than changing its
lookback/filter until the historical score becomes positive. A materially new
hypothesis or additional representative data is needed before another training
batch is justified. The existing one-day microstructure recording cannot by
itself establish performance across market regimes. A future investigation
should predefine the economic mechanism and a genuinely reserved chronological
confirmation; this run does not authorize claiming profitability or using the
untouched test set for selection. No further job was launched.

Verification only (no training):

```powershell
python experiments/breakout_baseline.py verify --out versions/version4.28_breakout_baseline/20261002T035459Z
```

Reproduction, unnecessary now: `python experiments/breakout_baseline.py run`.
