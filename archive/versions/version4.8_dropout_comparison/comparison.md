# Dropout comparison results

Primary endpoint delta (dropout off minus v4.7): **-4.31 percentage points** in final validation net return.

| Snapshot | v4.7 net return | Dropout-off net return | Difference | Off drawdown | Off profit factor |
|---|---:|---:|---:|---:|---:|
| 250,000 | -29.64% | -28.26% | +1.38 pp | 31.21% | 0.641 |
| 500,000 | -21.55% | -25.12% | -3.57 pp | 26.14% | 0.585 |
| 750,000 | -13.21% | -30.44% | -17.24 pp | 31.60% | 0.590 |
| 1,000,000 | -21.12% | -24.73% | -3.61 pp | 26.91% | 0.671 |
| 1,250,000 | -24.86% | -25.55% | -0.69 pp | 25.97% | 0.613 |
| 1,500,000 | -27.06% | -23.32% | +3.74 pp | 25.45% | 0.667 |
| 1,750,000 | -27.04% | -23.78% | +3.25 pp | 24.87% | 0.671 |
| 2,000,000 | -27.37% | -24.63% | +2.74 pp | 25.88% | 0.610 |
| Exact final | -23.40% | -27.71% | -4.31 pp | 29.01% | 0.605 |

Final zero-friction returns: baseline -5.60%; dropout off -0.57%.

This is one seed on the same validation period. Improved return is not proof of profitability or a robust causal effect. The held-out test was not evaluated. No changes to risk observations, feature scaling, reward, fees or other PPO settings were combined with dropout removal.

See manifest.json, verification.json, final_evaluation/evidence.json and comparison.json for hashes, checks and exact metrics.
