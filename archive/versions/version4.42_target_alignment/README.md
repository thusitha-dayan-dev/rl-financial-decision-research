# v4.42 — delayed target/execution alignment: completed

Accepted run: `registered_run/`. All216 fits and model-reload verification
completed in454.56 seconds (about7.6 minutes), excluding preparation/reporting.
No new live data was needed. The collector continued independently.

## Result and decision

Aligning the forecast target with the delayed simulated entry/exit did not
produce a model that passes the prespecified costs-adjusted screen. Both
recipes failed all six model/horizon screens at both crossing assumptions.
The target-alignment branch is closed at this budget; no extra seeds, horizon
selection, threshold changes or2M PPO batch follow from this result.

This resolves a concrete limitation in the earlier supervised diagnostic. It
does not establish a profit-restoring bug in the original RL agent. Some
outcomes improved, some worsened, and twelve paired net outcomes stayed at
zero because both recipes selected HOLD. No production source/config changed.

## Paired comparison

Both recipes were freshly fitted on IDENTICAL stride5 rows satisfying
`t+1+h < fitting boundary`:

- Original: predict close[t]→close[t+h].
- Aligned: predict close[t+1]→close[t+1+h].
- Both trade close[t+1]→close[t+1+h], with the same native v4.27 simulated
  cost/funding payoff arrays and outer scoring observations.

Current60 Ridge and combined301 Tree, horizons1/4/12h, three chronological
TRAIN folds, real and identically permuted controls, two earlier inner fits
and one outer fit:216 fits. The extra delayed-endpoint purge is applied to
BOTH recipes, so the refitted original baseline is deliberately not the
cached v4.27 model. One outer h4/fold1 row and some inner boundary rows are
excluded by the stricter purge. Small membership changes can change selected
thresholds. The new original baseline holds14 cases versus v4.27's13; do not
attribute that between-version difference to target alignment.

Threshold selection only used two earlier inner windows. Each needed positive
net and at least20 trades; otherwise HOLD. The unchanged grid was0/10/20/40/80
bps. Outer screen required at least20 trades and positive net in all three
folds, pooled selected net above matched shuffle and own threshold-zero net,
at BOTH1bp and5bps crossing/leg. Taker fee5bps/leg and historical funding remain.

## Results

| Recipe | Real model/fold/horizon cases | HOLD cases | Cases that traded | Positive trading cases at both costs | Model/horizon screens passed |
|---|---:|---:|---:|---:|---:|
| Original target, common purge | 18 | 14 | 4 | 0 | 0/6 |
| Aligned target, common purge | 18 | 13 | 5 | 2 | 0/6 |

The two positive aligned cases have only3 and7 trades, below the20-trade
minimum; their other folds do not demonstrate stable costs-adjusted value.
HOLD produces no exposure and zero PnL, not a profitable forecasting result.

All non-HOLD aligned cases, in **bps per opportunity** (including HOLD
opportunities in each window's denominator), not portfolio return percentages:

| Horizon | Model | Fold | Trades | Net1bp crossing/leg | Net5bps crossing/leg |
|---|---|---:|---:|---:|---:|
| 1h | Ridge | 2 | 3 | +0.02295 | +0.01812 |
| 4h | Ridge | 1 | 565 | -3.06178 | -6.69175 |
| 4h | Ridge | 2 | 13 | -0.23851 | -0.32220 |
| 4h | Tree/context301 | 2 | 7 | +0.66579 | +0.62115 |
| 12h | Ridge | 1 | 415 | -22.54147 | -30.53560 |

Among18 paired real cases, aligned-target MSE improved in6. Primary selected
net per opportunity improved in4, worsened in2, and stayed equal in12.
The12h Ridge first fold illustrates that alignment is not automatically
beneficial: original selected65 trades at-0.12417bps/opportunity; aligned
selected415 at-22.54147. Threshold and trade-count changes are downstream
consequences of fitting different labels under the same selection procedure.

Complete real/shuffle, threshold-zero/selected, both-cost and forecast metrics
are preserved in `registered_run/results.json`; readable paired table in
`registered_run/report.md`. `comparison.json` explicitly records both-cost
pass flags. No favorable case was selected to replace a failed recipe.

## Verification

- Eight new tests first failed before the new module existed, then passed:
  delayed-label arithmetic and gross-payoff identity, mirrored directions,
  strict extra-bar purge, gap/funding rejection, paired shuffles, causal
  features, threshold constraints, scoring boundaries and ledger components.
- Full project suite: **233 tests passed** before fitting (10.13 seconds).
- Independent read-only code review found no blocking issue. Two nonblocking
  reporting notes were resolved before fitting; no claim of an independent
  replication of the experiment is made.
- All216 saved model/scaler pipelines reloaded to exact predictions, with
  training indices/labels/endpoints, thresholds, metrics and screens reproduced.
-144 outer payoff parity cases matched frozen v4.27 arrays exactly. Inner
  cost arrays also matched the original earlier windows.288 independent
  selected/zero scalar ledgers reconciled price PnL, fees, crossing and funding.
- Separate saved-result review checked553 output artifact hashes,216 model
  files, topology, ledger arithmetic and both-cost screens. Recursive source,
  TRAIN-data and runtime pins remained valid.
- No validation or protected test set was evaluated. No new orders, PPO batch,
  production configuration change or collector restart occurred.
- Collector PID30508 remained running, current error null, source recipe
  unchanged, three recorded gaps and zero missed decisions. Last success was
 14.40 seconds old at the final status check, within its20-second polling cycle.

Evidence: `result_review.json`, `collector_check.json`, `preflight.json`,
`test_suite.log`, `run.log`, the frozen protocol and accepted-run manifest,
completion, verification and saved model/prediction artifacts.
The run's verification file was written before completion hashes existed and
reports0 hash checks; the separate post-completion result review verified553.

## Limits and next direction

These are repeatedly researched TRAIN folds and fixed simple predictors, not
a universal test of all features or RL algorithms. Training targets are gross
price returns; costs/funding enter selection/scoring. Simulated delayed closes
are not guaranteed executable prices. Labels overlap in training, and one
shuffle per model/fold does not provide a statistical null distribution.

Following the fixed stopping rule, do not keep extending this target-alignment
comparison. Further effort should address a separately specified economic
signal or incremental feature evidence, with sample adequacy and costs stated
before fitting. Preserve the unconfirmed funding-timing lead and continue
the ongoing L2/quote-quality collection. No missing fresh live data caused
this comparison to stop, and these results do not justify promoting the
existing model as profitable or requiring the user to retrain it now.

Reproduce saved-model verification only (already completed):

```powershell
python experiments/target_alignment.py verify
python scratch/v442_result_review.py
```

The default `run` output already exists and cannot be overwritten. A new run
is unnecessary. The user has no command to run to finish this task.
