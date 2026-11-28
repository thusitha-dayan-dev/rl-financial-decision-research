# v4.46 — collection stopped; training-prefix preflight completed

The user requested stopping collection and proceeding with the next research
work. Collector PID30508 and dashboard PID7992 were stopped after verifying
their exact command lines. No other process was targeted. Before/after SQLite
backups preserve the capture, including WAL-committed data. The stopped backup
passes SQLite integrity and28,685 raw-record hashes;8,680 committed ticks
replay to exactly the stored state. The final position is an unfinished
baseline PAPER position. It is preserved as open, not assigned a fabricated
exit or completed PnL. There were no real exchange orders to close.

The on-disk last committed health may still say running; fresh process status
correctly reports `stale_or_stopped` and process_alive false. No automatic
restart was added. The final backup is `stopped_capture/paper.sqlite` with its
original source manifest. Existing raw data and old experiment artifacts remain.

## What was implemented

`experiments/training_preflight.py` now provides a reusable diagnostic before
model fitting. For each declared training prefix it reports:

- Whether observed holding intervals admit any positive net LONG/SHORT after
  the specified fees, crossing and funding, even with perfect future knowledge.
- Training feature rows, distinct values, standard deviations and covariance
  effective dimension, to expose narrow feature support.

Only prefix values enter these statistics. No model was fitted, horizon chosen,
forecast recalibrated, protected test scored or production training behavior
changed. The pure helper is invariant to changes after the boundary. Command
loaders still read, validate and fingerprint the full previously researched
TRAIN file/full saved capture; that is explicitly not end-to-end suffix
validation invariance. This is a diagnostic report, not an automatic trading
gate or a proven minimum-history rule.

## Economic feasibility result

Historical TRAIN prefixes use the fixed55/70/85% boundaries, one-bar execution
delay and nonoverlapping holdings, with gaps excluded where available. Percent
below means the share of intervals where an UNTRADEABLE, future-known choice
of LONG or SHORT would be positive. It is not strategy accuracy or win rate.

| Holding period | Historical prefix range, crossing1bp/leg | Historical prefix range, crossing5bps/leg |
|---|---:|---:|
| 15 minutes | 56.33–60.89% | 37.70–41.92% |
| 1 hour | 75.12–78.05% | 61.09–65.39% |
| 4 hours | 86.62–89.13% | 78.46–81.36% |
| 12 hours | 92.02–93.02% | 87.46–89.67% |

Therefore the v4.45 observation that NONE of its32 scoring intervals could
cover costs is specific to that capture/interval sample. It cannot explain
all historical model losses as an impossible market or an inherently impossible
15-minute holding period. Historical opportunity existed; predicting which
direction to take beforehand remains the unsolved part. The earlier historical
1/4/12-hour model comparisons already failed their screens, so longer holding
alone is not a newly demonstrated fix. Do not pick12h because the oracle ceiling
is highest: it has fewer opportunities and makes no prediction-risk adjustment.

Captured TRAIN prefixes, separately from v4.45's scoring intervals:

| Prefix | Holding | Eligible opportunities | Positive future-known direction, crossing1bp | At crossing5bps |
|---|---|---:|---:|---:|
| 96 bars | 15m | 44 | 15 (34.09%) | 5 (11.36%) |
| 96 bars | 1h | 16 | 5 (31.25%) | 3 (18.75%) |
| 96 bars | 4h | 2 | 1 | 0 |
| 96 bars | 12h | 0 | n/a | n/a |
| 144 bars | 15m | 66 | 15 (22.73%) | 5 (7.58%) |
| 144 bars | 1h | 23 | 6 (26.09%) | 3 (13.04%) |
| 144 bars | 4h | 4 | 1 | 0 |
| 144 bars | 12h | 1 | 1 | 1 |

The last row is one observation, not evidence for a12h strategy. Training
opportunities also differ from the scoring period, demonstrating why a positive
training ceiling does not guarantee future profitable opportunities. All costs
retain5bps taker/leg and actual stored funding; displayed spread or maker fees
are not silently substituted. Historical funding uses its saved scheduled
boundary convention. Live funding uses actual timestamps, including millisecond
offsets. Report values are constant-notional bps, not account returns.

## Feature-support result

The captured training folds have88/131 rows for60 baseline or69 augmented
features (only1.28/1.90 rows per augmented feature). Thirteen inputs have just
two distinct training values: eleven daily indicators plus day-of-week sine
and cosine. This helps explain why the later values exposed in v4.45 can fall
far outside the training scale. It is not proof of a normalization arithmetic
bug, an assertion that69 inputs are always too many, or an excuse for claiming
more data alone guarantees improvement.

Historical phase-balanced prefixes have14,613/18,602/22,590 feature rows;
none of the60 features has two or fewer distinct values. Standardized covariance
effective dimension is about10.55–10.70 historically, versus3.28–3.36 for
captured baseline and3.93–3.98 augmented. These describe correlated feature
variation. They are NOT effective independent temporal sample sizes and cannot
establish statistical power or a required number of collection days.

The historical prefixes are exact55/70/85% fractions of the loaded TRAIN file,
not reused v4.42 scoring boundary indices. Feature support uses first48/stride5
as in the later phase-balanced diagnostics; the v4.15 loader's stride47 recipe
is not rerun. Economic sampling has its own first48, stride h+1. No historical
results here are advertised as exact replay of an earlier trading strategy.

## Verification and one diagnostic adapter fix

- Five focused tests pass; full project suite256 tests pass.
- Future suffix mutation, strict endpoint boundaries, nonoverlap, gap removal,
  insufficient/invalid inputs, scalar fee/funding and constant features checked.
- Independent reviewer ran focused tests and randomized synthetic economic
  comparisons against the inherited ledger at all horizons/costs, with no
  critical or important blocker. Review did not execute market research.
- Initial diagnostic run stopped before creating output because its new live
  funding adapter assumed settlements exactly on candle boundaries. Recorded
  settlements have millisecond offsets. A failing regression was added, then
  the adapter was corrected to bucket `(previous_close, close]`; exact entry
  excluded, entry+1ms included, after-exit excluded. This was a new diagnostic
  adapter error, not a newly found original PPO/collector funding bug.
- Price/cash arithmetic uses float64; historical float32 storage precision
  cannot be recovered. Current source/data/runtime pins and saved report hashes
  verify; complete report recomputation matches exactly without fitting.

The preflight implementation and research report are complete. The chosen
next direction is a separately designed historical representation/calibration
comparison, with sufficient training history and a fixed cost-aware Trade/HOLD
rule, rather than another sweep on the failed short L2 capture. Before building
it, its proposed transformation must be checked against already completed
feature/normalization studies so it addresses a genuinely unresolved mechanism.
No new long job, collector, horizon search or 2M PPO run was started here.

For this completed work the user has no training command to run. Reproduce the
saved diagnostic only (collector remains stopped):

```powershell
python experiments/training_preflight.py verify
```

Evidence: `training_prefix_report/`, `collector_state_replay.json`,
`stopped_capture_audit.json`, `full_tests_final.log`, `verification.log` and
`review.json`. Failure evidence is preserved in `run_attempt1_failure.json`.
