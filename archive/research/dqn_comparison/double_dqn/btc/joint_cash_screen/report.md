# Joint-feature cash screen

Fixed 60-feature Ridge(alpha=100), fitted on base block 1 separately per seed; positive predicted best-side cash triggers entry, otherwise WAIT. No tuning.

Later cells: positive cash 1/12; full screen 1/12.

| Seed | Block | Cost | Entries | Selected cash | Matched random | Original cash | Pass |
|---|---|---|---:|---:|---:|---:|---|
| 42 | 2 | Base | 103 | -758.38 | -840.27 | -2022.60 | False |
| 42 | 2 | Stress | 108 | -1129.05 | -1342.66 | -3023.28 | False |
| 43 | 2 | Base | 66 | -455.05 | -373.77 | -394.96 | False |
| 43 | 2 | Stress | 65 | -693.90 | -677.02 | -853.35 | False |
| 44 | 2 | Base | 45 | 66.08 | -82.41 | -1153.28 | True |
| 44 | 2 | Stress | 45 | -144.31 | -291.47 | -1769.56 | False |
| 42 | 3 | Base | 42 | -74.37 | -215.70 | -2009.39 | False |
| 42 | 3 | Stress | 42 | -380.13 | -406.64 | -2880.51 | False |
| 43 | 3 | Base | 48 | -418.20 | -460.95 | -606.12 | False |
| 43 | 3 | Stress | 51 | -656.70 | -717.07 | -947.33 | False |
| 44 | 3 | Base | 7 | -10.60 | -4.18 | -624.85 | False |
| 44 | 3 | Stress | 7 | -28.54 | -66.38 | -1184.04 | False |

Decision: Close this exact additive predictor. No new RL fit or promotion is justified.

New evidence tests joint additive prediction of net cash, unlike the earlier univariate screen. It does not test nonlinear interactions, hourly history, original WAIT states or model feature use. This conditional reused-development sample cannot establish absence of market signal. Shared timestamps and overlapping horizons make cells dependent. Cash uses isolated branches at original account sizes, not an executable equity curve. No held-out confirmation or causal attribution.

Internal source, timing, frozen-matrix and saved arithmetic checks passed. Independent review remains pending before any promotion; it was not performed.

[Protocol](plan.md) · [Cells](cells.csv) · [Frozen models](models.json) · [Verification](verification.json) · [Predecessor mapping](previous_documents/mapping.json)

Execution note: the initial matrix check halted on float32/float64 rounding, with maximum difference 0.00000768 USDT in the first cell. Evaluation resumed from the unchanged frozen coefficients without refitting. A 0.00002 numerical tolerance and exact action equivalence passed in all cells. Initial source is retained in run_initial.py; the original model receipt pins its hash. No economic criterion changed.
