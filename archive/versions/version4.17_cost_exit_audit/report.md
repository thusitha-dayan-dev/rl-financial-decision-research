# v4.17 frozen-signal cost/exit audit

All results are TRAIN diagnostics, not an independently selected profitable strategy.
Historical funding remains active in every case; signals are frozen, no refits.

| Arm | Scenario | Fold 1 % | Fold 2 % | Fold 3 % |
|---|---|---:|---:|---:|
| ridge | native | -10.7233 | -9.1953 | -7.2085 |
| ridge | no_fees | -6.2708 | -5.3791 | -3.6425 |
| ridge | no_crossing | -3.1025 | -2.1972 | -0.6731 |
| ridge | no_execution_cost | 1.6805 | 1.8189 | 3.1135 |
| ridge | cap48 | -9.2856 | -8.7297 | -8.2281 |
| ridge | no_trailing | -11.6148 | -6.7182 | -4.8418 |
| combined301_tree | native | -8.3629 | -13.1077 | -4.3303 |
| combined301_tree | no_fees | -3.8767 | -9.5677 | -1.2029 |
| combined301_tree | no_crossing | 2.5134 | -8.2795 | 2.5007 |
| combined301_tree | no_execution_cost | 7.3843 | -4.5368 | 5.7410 |
| combined301_tree | cap48 | -8.1837 | -14.0349 | -6.5356 |
| combined301_tree | no_trailing | -13.8081 | -15.3201 | -2.7306 |

## Limits

Native replays reproduce original saved curves/trades/metrics exactly.
Zero-cost cases are diagnostic sensitivity, not calibrated market execution.
Costs affect fills, quantities, SL/TP, equity and later eligibility. The full
counterfactual replay therefore differs from adding costs back to native trades.
raw_directional_pnl in the trace is a same-path, same-quantity accounting term.
It is not a tradable cost-free return or a unique causal allocation of losses.
Exit alternatives retain original entry signals trained on native outcomes.
Only cap48 and no_trailing use changed exits; both retain full native costs.
The cap executes after historical funding at the reached close; protective
intrabar exits retain priority. No-trailing retains initial SL/TP and gates.
All folds reset $10,000; unchanged flat cash remains 0%. Multiple prior tests
and a single shuffled control per arm/fold limit statistical interpretation.
Elapsed seconds: 180.9
