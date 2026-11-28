# v4.43 L2 incremental feature comparison preparation

**Latest status, 2026-10-04 13:26 Sri Lanka:** the fixed first-four-day
comparison has irrecoverably failed its data-quality gates. Do not execute
the earlier planned fitting commands simply because October 6 arrives. The
collector remains running; no market model was fitted. Details below supersede
the earlier readiness estimates, which are retained as historical evidence.

The three requested tasks are implemented: captured-data audit, paired
comparison code/tests, and a protocol fixed before captured-market fitting.
**No captured-market model has been fitted.** The current sample gate is closed.

## Data audit at the first preparation

`prepared_initial` is an independent SQLite backup and frozen feature export.
It does not replace the live database. Audit results:

- SQLite integrity OK; 10,019 compressed raw records verified by SHA256.
- 3,044 committed ticks matched to raw depth; 3,041 accepted and 3 rejected.
- 69 completed 15-minute decisions, each with a causal fresh book. Rejected
  quotes never supply features. Receipt uncertainty and exchange-event age
  are checked separately; no stale book is imputed.
- Three collector gaps already existed. Excluding label intervals intersecting
  those gaps and the two uncompleted label endpoints leaves 61 eligible labels
  out of 67 currently completed labels (91.04%). This is different from the
  live dashboard's approximately 98.6% 30-second-slot coverage metric.
- Existing 60 market feature names/order verified; augmented input has 69
  features. Collector recipe matches its pinned source manifest.
- Historical network-error records remain in the capture; health at the
  snapshot was running, current error null. Those records are not 22 current
  failures or 22 bad candle decisions.

Evidence: `prepared_initial/quality.json`, `book_lineage.parquet`,
`source_manifest.json`, `completion.json` and `preparation_verification.json`.
The last file verifies 23 prepared artifact hashes and the current source/runtime
pins, and confirms an actual attempted comparison with this input is rejected
before an output directory or model is created.

## Comparison and data gates

The full rules are in [protocol.md](protocol.md). Both feature arms use the
same decisions, strict delayed-label purge and chronological folds. One fixed
Ridge model configuration, one 15-minute horizon, one-bar entry delay, one
fixed Trade/HOLD threshold, matched shuffled-label controls: 12 fits once ready.
This isolates additional feature information in a supervised pilot; it is not
another PPO experiment or an evaluation of saved PPO weights.

Both cost cases include the user's taker fee 5bps per leg, crossing 1/5bps
per leg, and historical funding settlement marks/rates. The reported maker
fee 2bps is not used without evidence of passive fills. Outcomes are simulated
fixed-notional bps, not leveraged portfolio returns or achieved live fills.

The window is anchored at **2026-10-02 10:15 Sri Lanka time**: 384 decision
slots plus two delayed endpoints. The final endpoint is **2026-10-06 10:30
Sri Lanka time**, assuming continued successful collection and candle/funding
availability. This is based on the already-running capture; no new four-day
countdown starts today. Reaching that time does not override coverage gates.

Required: >=90% valid common window coverage, >=160 training observations and
>=24 nonoverlapping evaluation opportunities per fold. A preliminary lead
also needs >=10 trades and positive net in each fold at both costs, pooled
net above baseline and augmented shuffle, and lower MSE than the baseline.
These gates are engineering screening rules, not a statistical power claim.
No pass would establish profitability from four days of one market regime.

## Historical context and limitations

Production indicator formulas require earlier candles, especially daily
indicators. Public candles were fetched for warmup only, in this isolated
folder: 1344 prior 15-minute bars, 672 hourly/four-hourly and 800 daily bars.
Thus public raw context includes dates within earlier reserved calendar periods;
it would be inaccurate to say those calendar prices were never read. No saved
validation/test dataset, prior protected labels, or model evaluation on those
periods was read or performed. Only forward-capture rows can become training or
evaluation examples. The finite warmup may differ slightly from indicators
initialized from the full production history; both arms share it exactly.

The data is periodically sampled REST top-20 depth, not a continuous full-depth
order book or fill simulator. The study is about incremental information at
15-minute decisions with delayed fills; a failed result does not rule out
shorter-horizon L2 signals. Future gap rejection is retrospective data-quality
filtering, not an implementable advance knowledge of connectivity. Small,
related windows and one shuffled control do not provide a significance test.

## Verification and use

New tests cover delayed target/fee/funding arithmetic, strict purge, no overlap,
shared eligibility, stale/rejected/future books, complete higher-frame candle
availability, prefix invariance of all 60 baseline features, train-only scaler,
insufficient-data blocking, no overwrite and exact saved-model replay on a
synthetic fixture. The synthetic fixture is software validation, not market
evidence. Full project suite: 246 tests passed. Joblib emits an upstream NumPy
shape-assignment deprecation warning; exact reload checks still pass. No package
or pinned production source was changed to silence it.

A separate read-only reviewer reported no actionable findings in the two new
modules, two test files and protocol, and independently reran all 13 focused
tests. That review did not assess profitability, achieved costs or the entire
upstream collector. See `review.json`. The final `collector_check.json` confirms
the original process remains alive, with no current error and unchanged recipe.

The user has no command to run now; let the existing collector continue.
After the fixed endpoint, prepare a NEW snapshot, then run if gates pass:

```powershell
python experiments/l2_increment.py prepare --out versions/version4.43_l2_increment/prepared_final
python experiments/l2_increment.py run --prepared versions/version4.43_l2_increment/prepared_final --out versions/version4.43_l2_increment/registered_run
python experiments/l2_increment.py verify --out versions/version4.43_l2_increment/registered_run
```

Preparation and fitting refuse an existing destination. Do not delete/reuse an
accepted folder to rerun. A failed coverage gate or negative screen is recorded
as such; do not silently move the capture window or search thresholds. The
collector is not stopped by preparation, fitting, or verification. No automatic
training scheduler was started by this task.

## Follow-up audit: 2026-10-04 01:15 Sri Lanka time

The requested continuation was checked against a new read-only snapshot,
`prepared_39h_20261003T1945Z`. About 39 hours have elapsed; the fixed comparison
is still not eligible to run. There are 156 of 386 required closed candles,
with 135 eligible labels out of 154 completed labels (87.66%). Every candle
has a fresh qualifying book, but 19 completed label intervals intersect recorded
collector gaps. The 35.16% full-window readiness metric includes future slots
not yet collected; it must not be confused with observed-label quality.

SQLite integrity passed, 22,376 raw hashes and 23 prepared artifact hashes
verified, and source/runtime pins match. Of 6,784 committed ticks, 6,776 are
usable and eight rejected. Collector PID 30508 remains running with no current
error. There are 13 recorded gaps. The snapshot contains 100 historical network
error records: 97 `Clock observation too uncertain`, one DNS failure and two
TLS handshake timeouts. These counts do not establish a model/reward bug or
100 current failures. Timing-rejected observations remain excluded; no quality
threshold was relaxed and no pinned collector source was changed.

The window can still meet its overall 90% gate: if all remaining slots are
valid, maximum coverage is 365/384 (95.05%). Another 19 invalid decision slots
can be tolerated by that overall gate; fold-specific gates still apply and
passing is not guaranteed. Do not slide the window or replace excluded history.
Its final endpoint remains **2026-10-06 10:30 Sri Lanka time**, approximately
57 hours 15 minutes after this check. This is an earliest readiness time,
not a promise of adequate coverage or positive performance.

The actual comparison entry point rejected this incomplete input before creating
an output directory/model. All 13 focused tests passed again. No captured-market
fits, PPO runs or performance-based setting changes were made. The remaining
authorized comparison uses the commands above after the fixed endpoint and
only if the gates pass. Collector continues. Evidence:
`check_39h_20261003T1945Z.json`, `check_39h_20261003T1945Z.log`, and
`focused_tests_39h.log`.

## Follow-up audit: 2026-10-04 13:26 Sri Lanka time

New read-only snapshot `prepared_51h_20261004T0756Z`: 205 closed bars of the
required 386, with 157 eligible labels out of 203 completed labels (77.34%).
There are 25 recorded gaps and 46 already ineligible completed label slots.
The two most recent bars lack completed delayed labels and are not counted
as failures. Of 205 decision books, 203 are fresh and two stale; recorded
gaps also invalidate otherwise fresh-book decision-to-exit intervals.

Even if every remaining slot is valid, at most 338/384 (88.02%) decision
slots can be valid, below the 346 required for the 90% coverage gate. The
first fold's fully elapsed training window also has only 153 valid rows,
below its required 160. More time cannot repair either constraint inside
the frozen window. This is a data-quality gate failure, not a negative
model-performance result. The former October 6 endpoint is no longer a
promise that fitting can proceed; do not slide/extend the window or relax
thresholds to obtain a result.

Subsequent explicit user request to use existing data was completed separately
as [v4.45 exploratory short-sample study](../version4.45_l2_short_sample/README.md).
That study does not change or pass these original gates; it fitted eight
models on a disclosed smaller sample and reported negative results.

SQLite integrity, 28,510 raw hashes, 23 prepared artifact hashes and current
source/runtime pins passed. There are 8,628 committed ticks, 8,618 usable and
10 rejected. Historical errors: 178 clock-observation uncertainty rejections,
15 TLS handshake timeouts, one DNS failure and one read timeout. These are
error records, not independent gaps; their causal distribution needs a timing
audit before selecting a collection fix. No pinned source was changed.
Collector was running, alive, current error null at the final check.

The actual comparison entry point rejected this input before creating a model
or output directory. Evidence: `check_51h_20261004T0756Z.json` and its log plus
the new prepared snapshot. Preserve all data: it still supports operational
diagnostics and future explicitly specified exploratory work. The next action
is collection timing/reliability diagnosis and a separately recorded future
comparison design if warranted, rather than waiting for this frozen study to
become eligible or pretending the quality failure is a trading conclusion.
