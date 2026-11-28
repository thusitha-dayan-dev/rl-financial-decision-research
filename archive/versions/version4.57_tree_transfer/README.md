# v4.57: frozen development transfer failed

Evaluated both v4.56 candidates once on previously used v4.11 validation,
2023-12-13 through2025-03-06. This is development transfer, not an untouched
confirmation. No refitting, threshold changes, reserved test or September access.

| Horizon | Margin | Trades (long/short) | Net1bp | Net5bp | Gross before costs |
|---|---:|---|---:|---:|---:|
| 1h | 20 | 41 (16/25) | -1893.17 | -2221.54 | -1404.03 |
| 4h | 40 | 34 (5/29) | -912.56 | -1185.75 | -512.23 |

All PnL units are summed constant-notional trade bps, not account percentages.
Taker5bps/leg and historical funding included; crossing1/5bps per leg. Gross
losses show that execution costs alone do not explain these candidate failures.

The1h thirds have11/17/13 trades and all lose at both costs. The4h thirds have
8/14/12trades: first positive, latter two negative at both costs. Both miss60
total trades;4h also misses10 in first third. Both trail same-time alwaysLONG.
Removing five largest winners leaves stress net -3261.76/-2854.31bps. Full
third/month/component/tail summaries are in registered_run/results.json.

Both frozen screens FAIL. Close this transfer experiment: no candidate promotion,
threshold retry, sign flip, final-test evaluation or large PPO run. Failures are
evidence against these particular frozen candidates, not proof no edge exists.
The next no-fit v4.58 audit separates prediction/direction, costs and feature
distribution changes. Validation remains consumed development data.

Five focused tests and full300-test suite passed. Pre-run independent review
caught a generic end-index off-by-one and missing reporting fields. Both were
fixed and covered by regressions before evaluation; the pinned43187-row grids
were unaffected. Exact artifact replay checks all6hashes and1500independent
scalar component checks. Models/source/data pins and actions remain unchanged.

Post-run independent review was requested but the reviewer stopped at a service
usage limit. Do not represent this run as independently reviewed after execution.
Numerical replay, scalar accounting and tests passed; pre-run review completed.

Optional read-only replay:

```powershell
python experiments/tree_transfer.py verify
```
