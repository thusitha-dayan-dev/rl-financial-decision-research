# BTC feature usefulness on saved entry outcomes

Direction selected from block 1 — 1-d_close, sign 1.
WAIT selected from block 1 — dow_cos, sign 1.

- direction positive rank — 9/12 later cells.
- direction positive cash — 0/12 later cells.
- direction pass — 0/12 later cells.
- wait auc above half — 7/12 later cells.
- wait positive retained cash — 0/12 later cells.
- wait beats matched skip — 4/12 later cells.
- wait pass — 0/12 later cells.

| Seed | Block | Cost | Rows | Direction rho | Direction cash | WAIT AUC | Kept | Kept cash | Skip uplift | Matched skip uplift |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 42 | 2 | Base | 235 | 0.071 | -1332.20 | 0.532 | 138 | -1192.56 | +830.05 | +741.73 |
| 42 | 2 | Stress | 236 | 0.097 | -1965.67 | 0.515 | 136 | -1733.62 | +1289.65 | +1184.86 |
| 43 | 2 | Base | 94 | 0.002 | -456.16 | 0.456 | 48 | -212.80 | +182.16 | +189.96 |
| 43 | 2 | Stress | 95 | 0.015 | -906.54 | 0.462 | 48 | -449.05 | +404.30 | +413.58 |
| 44 | 2 | Base | 105 | 0.113 | -439.42 | 0.560 | 71 | -714.54 | +438.74 | +474.85 |
| 44 | 2 | Stress | 106 | 0.129 | -917.28 | 0.519 | 72 | -1148.78 | +620.78 | +637.14 |
| 42 | 3 | Base | 218 | 0.034 | -1324.50 | 0.455 | 128 | -1334.21 | +675.18 | +843.15 |
| 42 | 3 | Stress | 217 | -0.013 | -2299.16 | 0.465 | 129 | -1853.41 | +1027.09 | +1132.72 |
| 43 | 3 | Base | 69 | -0.072 | -565.38 | 0.516 | 39 | -194.11 | +412.01 | +314.81 |
| 43 | 3 | Stress | 72 | -0.030 | -920.65 | 0.523 | 42 | -447.59 | +499.74 | +429.17 |
| 44 | 3 | Base | 114 | 0.100 | -564.35 | 0.459 | 72 | -488.68 | +136.18 | +240.44 |
| 44 | 3 | Stress | 116 | 0.109 | -955.14 | 0.518 | 73 | -709.27 | +474.76 | +536.76 |

Neither selected rule met its screening criteria across all later cells. Do not promote these rules on this evidence.

This measured association and two explicitly specified single-feature rules. It does not measure what the DQN or PPO network uses, or what would happen after removing a feature and retraining. Time-of-day sine/cosine coordinates and nonlinear interactions can contain information missed by this one-feature monotonic screen.

Features come from the request bar, one row before execution, using the native 60-column preprocessing before online normalization. Source, time-index and delayed-action ledger identities were checked. Funding settlement outcomes were excluded from features. LONG and SHORT targets include native costs and funding under the saved isolated trade convention of at most 96 bars. WAIT is zero cash for the isolated comparison. Reported totals use original per-opportunity account sizes and do not compose into a portfolio return. Changes in replacement entries, occupancy and sizing require sequential evaluation.

The sample is 2,547 executed entries from the frozen DQN policies. Original WAIT decisions and 257 entries lacking the full 96-bar horizon are excluded. Shared market timestamps, overlapping target horizons and seeds/costs prevent treating rows or cells as independent market evidence. Features and labels are evaluated on already consumed development periods. Selection over 60 features is optimistic on block 1; frozen later scoring reduces selection bias but does not create a fresh holdout. No p-values, causal attribution or claim that low-scoring features are useless.

[Plan](plan.md) · [Frozen selection](selection.json) · [All feature scores](all_feature_scores.csv) · [Exploratory recurring associations](exploratory_associations.md) · [Selected-rule economics](cells.csv) · [Row decisions](decisions.csv) · [Input verification](verification.json).
