# v4.60: fixed one-year history does not improve Tree60

Completed18new multioutput fits (36scalar estimators) on reused TRAIN, with
one fixed365-day history and every other tested recipe choice unchanged.
Baseline is the saved expanding-history Tree60. No validation, final test,
September outcomes, new collection, production training or orders.

| Horizon | Recent-history trades by fold | Recent net1/5bps | Baseline net1/5bps |
|---|---|---|---|
| 1h | 0 / 0 / 0 | 0 / 0 | +1659.83 / +1275.49 |
| 4h | 162 / 0 / 0 | -5091.23 / -6386.58 | +2070.07 / +1566.40 |

Units are summed fixed-notional trade bps, not account percentages. Five-bps
taker fee each leg and signed funding included. The zero result is allHOLD,
not a profitable model. Both fixed improvement screens FAIL.

Pooled gross MSE also worsens:3397.45->3429.10 at1h and12634.37->12799.21
at4h. Merely removing older history is not a supported remedy in this comparison.
This does not prove every adaptation method fails or that temporal drift is
absent; the study tested one window, not a window sweep.

All12fold/arm rows, both costs and prediction errors are in comparison.md.
Exact components, thresholds, counts and screen failures are in
registered_run/results.json. 1h margins areNone throughout;4h fold1 selects20,
folds2/3None. About7004-7007outer training labels remain per recent fit.

Two focused tests include a real synthetic18fit orchestration, exact no-refit
byte-identical replay, parent membership/target checks and tampering rejection.
Full307-test suite passed. Real-data replay verifies50artifact hashes,
all18saved models/predictions/decisions and original source/data fingerprints.
Five-hour/20-minute cooling hooks remain; no rest was due. Dependency warnings
were deprecations, not failures. No claim of independent review for this run:
the reviewer was unavailable after its service usage limit.

Decision: reject this particular history-window change and keep production
unchanged. Do not launch a new PPO batch or expose the final test based on it.
The consolidated findings and research continuation boundary are in
../version4.61_research_checkpoint/README.md.

```powershell
python experiments/tree_recency.py verify
```
