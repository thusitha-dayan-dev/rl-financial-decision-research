# v4.29 frozen-trade attribution — completed

Accepted run: `20261002T040636Z`, 2026-10-02 Asia/Colombo.
User requested continued analysis of whether small positive components can
combine into a reliable positive strategy. The 370 frozen v4.28 trades were
examined once, with no retuning, model fitting or holdout access.

## Decision

There are real positive contributions in this historical replay, but they do
not currently form a demonstrated stable cost-covering signal. At the lower
crossing assumption, 156 profitable trades are mostly offset by 214 losing
trades. Aggregate net is only 4.29% of the absolute sum of losing trade PnL
(profit factor 1.0429). Under the higher crossing assumption, profit factor is
0.9669 and aggregate net is negative.

No prespecified trend/volatility/volume cell is positive with at least20 trades
in every fold under both costs. Long-only selection also fails that criterion.
Therefore no new entry filter, ensemble, PPO batch or holdout promotion is
justified by this attribution. This bounded investigation is complete.

## Distribution and concentration

All numbers are fixed raw-entry-notional bps; sums are accounting aggregates,
not portfolio return percentages. Trade costs include 5bps taker fees per leg,
historical funding and hypothetical 1bp or5bps crossing per side.

| Measure | 1bp crossing | 5bps crossing |
|---|---:|---:|
| Trades | 370 | 370 |
| Winning / losing | 156 / 214 | 149 / 221 |
| Win rate | 42.16% | 40.27% |
| Mean net bps/trade | +4.4315 | -3.5728 |
| Median net bps/trade | -37.5429 | -45.5335 |
| Average winning trade bps | +255.3188 | +259.1504 |
| Average losing trade bps | -178.4583 | -180.7029 |
| Profit factor | 1.0429 | 0.9669 |
| Total net bps | +1639.6568 | -1321.9198 |
| Total excluding largest winner | -43.7348 | -2996.6320 |
| Total excluding top5 winners | -4817.4797 | -7739.3886 |

The largest winner contributes1683.3916bps at lower costs, greater than the
small net total. However, it is only4.23% of total winning PnL; the top5 are
16.21%, top10 are26.24%. Thus it would be misleading to say all gross profits
come from one trade. The narrow margin between total wins and losses is what
makes the final sign sensitive to one large winner. Tail dependence is common
in asymmetric strategies and is not by itself proof of a bug or nonviability.
Removing winners is a sensitivity calculation, not a tradable filter.

## Direction varies with time

Mean net bps/trade at lower crossing:

| Direction | Fold1 | Fold2 | Fold3 | Pooled |
|---|---:|---:|---:|---:|
| LONG | -23.904 | +60.663 | +5.037 | +13.621 |
| SHORT | +20.637 | -11.083 | -31.055 | -4.858 |

Selecting LONG because its pooled result is positive would hide the losing
first period. At higher costs its third period also becomes negative. SHORT
is positive only in the first period. These are observed outcomes, not a rule
for choosing direction before entry. Every decision month is reported in the
run's report; months are also not independent untouched test samples.

## Entry-known explanatory partitions

Definitions were fixed before individual-trade attribution: direction-aligned
7-day return; trailing24h volatility above/below a fixed pre-fold median; and
current/prior24h median volume ratio >=3 versus <3. No conjunctions or threshold
search. Both cells of every partition, every fold and both costs are reported.

The volume-ratio >=3 cell has lower-cost means +24.125, +34.363, -13.101 bps
across folds (110/109/108 trades). That is an interesting descriptive contrast
with the low-volume cell, but it still loses in the last fold and cannot be
promoted as a stable signal. The high-volatility cell has only18 and2 trades
in folds2/3, so those estimates are sparse. Neither trend-aligned nor nonaligned
cells are consistently positive. No result establishes causation.

Volatility cutoff is0.003170462461049824, the median of trailing96-bar sample
log-return standard deviations calibrated from indices672..73132. Last
calibration timestamp is2022-02-26 19:00 UTC, before the first scoring decision.
No future scoring candles contribute to that cutoff. Entry features use only
completed observations through the decision bar.

Subgroup totals keep original schedules. They do not simulate skipped entries
freeing capacity, so they are not backtests of filtered strategies. The channel
and volume-confirmed v4.28 recipes have identical executed trades; combining
them would duplicate exposure, not provide independent positive components.

## Verification and artifacts

- Full suite:167 tests passed, including concentration edge cases, feature
  future-independence, fixed calibration, label boundary and screen tests.
- Fresh verify exactly reloaded the370-row ledger and reproduced all metrics.
- 3700 scalar gross/fee/crossing/funding/net component comparisons agreed with
  saved parent outcomes, using raw candles and direct funding slices.
- Parent sources/data/runtime/artifacts and all5 final run hashes verified.
- Chart visually inspected; it displays cumulative constant-notional PnL and
  individual trades, never labels the curve as account equity or drawdown.
- No independent agent review was performed. Tests, self-review and independent
  accounting calculations are reported separately from peer review.

Files in the accepted run: `trades.parquet`, `results.json`, `report.md`,
`attribution.png`, `manifest.json`, `completion.json`, `status.json`.
Reproducible code: `experiments/trade_attribution.py`; protocol here is pinned.

Audit command, no training:

```powershell
python experiments/trade_attribution.py verify --out versions/version4.29_trade_attribution/20261002T040636Z
```

## What happens next

Keep this branch of the research closed at a failed robustness screen. Do not
discard the positive observations, but do not train on a winner-picked subset.
A future candidate needs a distinct, causal-before-entry signal hypothesis
and prospective/otherwise reserved chronological confirmation. The current
results do not prove all possible signals fail or identify a single original
PPO bug. They do show that repeatedly training or combining these same recipes
is not yet supported. No new job or data collector was started in this step;
production configuration and protected validation/test data remain untouched.
