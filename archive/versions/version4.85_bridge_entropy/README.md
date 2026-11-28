# Production bridge entropy comparison — complete

Treatment registered gate: **FAIL**.
Signal seeds: {'42': False, '43': False, '44': False}; null validity: True.
Baseline entropy 0.03; treatment entropy 0.0. All other declared settings
and exact 65,536-transition endpoints matched. Baseline is reused pinned
evidence with fresh exact replay, not a new fit. Synthetic inference only.

## Original gate evaluation sets

Net is simulated USDT per 256-step episode averaged over 32 episodes.
These are the original v4.83 sets. Deterministic and sampled sets differ.

| Arm | Seed | Mode | Baseline net | Treatment net | Delta | Baseline trades | Treatment trades | Baseline DD | Treatment DD |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | 41.7187 | 30.7454 | -10.9733 | 19 | 14 | 0.067% | 0.067% |
| signal | 42 | sampled | -0.1732 | -5.8648 | -5.6916 | 78 | 77 | 1.243% | 1.248% |
| null | 42 | deterministic | 0.0000 | 0.0000 | +0.0000 | 0 | 0 | 0.000% | 0.000% |
| null | 42 | sampled | -17.6974 | -24.8673 | -7.1699 | 54 | 46 | 1.245% | 1.248% |
| signal | 43 | deterministic | 6.5827 | 0.0000 | -6.5827 | 3 | 0 | 0.067% | 0.000% |
| signal | 43 | sampled | -23.8006 | -19.0930 | +4.7076 | 64 | 55 | 1.248% | 1.245% |
| null | 43 | deterministic | 0.0000 | 0.0000 | +0.0000 | 0 | 0 | 0.000% | 0.000% |
| null | 43 | sampled | -23.4135 | -0.9530 | +22.4605 | 53 | 33 | 1.248% | 0.834% |
| signal | 44 | deterministic | 107.9918 | 117.1763 | +9.1846 | 76 | 69 | 0.485% | 0.485% |
| signal | 44 | sampled | -7.1982 | -7.1982 | +0.0000 | 78 | 78 | 1.655% | 1.655% |
| null | 44 | deterministic | 0.0000 | 0.0000 | +0.0000 | 0 | 0 | 0.000% | 0.000% |
| null | 44 | sampled | -15.5253 | -10.7659 | +4.7594 | 63 | 62 | 1.655% | 1.248% |

## Original-set economic totals

Gross includes execution spread/slippage. Totals cover 32 episodes.

| Arm | Seed | Mode | Baseline gross | Treatment gross | Baseline fees | Treatment fees | Baseline funding | Treatment funding |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | 1368.199 | 1007.878 | 32.004 | 23.549 | 1.198 | 0.477 |
| signal | 42 | sampled | 159.633 | -20.050 | 166.642 | 165.483 | -1.465 | 2.140 |
| null | 42 | deterministic | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| null | 42 | sampled | -448.795 | -691.644 | 118.986 | 103.164 | -1.464 | 0.947 |
| signal | 43 | deterministic | 215.939 | 0.000 | 5.054 | 0.000 | 0.239 | 0.000 |
| signal | 43 | sampled | -619.001 | -488.743 | 141.193 | 121.047 | 1.425 | 1.185 |
| null | 43 | deterministic | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| null | 43 | sampled | -631.787 | 39.915 | 117.704 | 70.665 | -0.258 | -0.254 |
| signal | 44 | deterministic | 3594.990 | 3872.718 | 140.718 | 123.812 | -1.464 | -0.737 |
| signal | 44 | sampled | -60.288 | -60.288 | 167.653 | 167.653 | 2.403 | 2.403 |
| null | 44 | deterministic | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| null | 44 | sampled | -359.076 | -209.610 | 137.497 | 134.424 | 0.236 | 0.475 |

## Matched-path decision diagnostics

Both modes here use the original deterministic paths. Account/recurrent
histories may differ. These diagnostics do not replace the gate sets.
Probability is the mean mass on the hidden correct class, not a calibrated
estimate of market prediction confidence. Null visible cues are unrelated.

| Arm | Seed | Mode | Baseline net | Treatment net | Baseline correct P | Treatment correct P | Baseline entropy | Treatment entropy |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | 41.7187 | 30.7454 | 38.10% | 39.21% | 1.082230 | 1.063751 |
| signal | 42 | sampled | -0.5225 | 0.2811 | 38.10% | 39.21% | 1.082193 | 1.063633 |
| null | 42 | deterministic | 0.0000 | 0.0000 | 39.89% | 41.92% | 0.953373 | 0.842864 |
| null | 42 | sampled | -18.2945 | -21.0538 | 39.90% | 41.93% | 0.952156 | 0.841158 |
| signal | 43 | deterministic | 6.5827 | 0.0000 | 39.02% | 41.90% | 1.076478 | 1.033154 |
| signal | 43 | sampled | -29.1526 | -20.9279 | 39.08% | 41.99% | 1.075836 | 1.031171 |
| null | 43 | deterministic | 0.0000 | 0.0000 | 41.44% | 49.57% | 1.000619 | 0.722368 |
| null | 43 | sampled | -28.4101 | -8.4604 | 41.53% | 49.63% | 0.998162 | 0.719786 |
| signal | 44 | deterministic | 107.9918 | 117.1763 | 36.40% | 36.48% | 1.093400 | 1.093246 |
| signal | 44 | sampled | -19.1391 | -19.1391 | 36.40% | 36.48% | 1.093398 | 1.093237 |
| null | 44 | deterministic | 0.0000 | 0.0000 | 35.77% | 36.39% | 1.085706 | 1.078042 |
| null | 44 | sampled | -30.9822 | -25.7583 | 35.77% | 36.39% | 1.085688 | 1.077988 |

## Treatment entry errors on matched paths

| Arm | Seed | Mode | Missed directional | Wrong directional | NONE entries | Argmax accuracy | Selected accuracy |
|---|---:|---|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | 49 | 0 | 0 | 61.72% | 61.72% |
| signal | 42 | sampled | 26 | 9 | 38 | 61.72% | 42.97% |
| null | 42 | deterministic | 63 | 0 | 0 | 50.78% | 50.78% |
| null | 42 | sampled | 43 | 10 | 23 | 50.78% | 40.62% |
| signal | 43 | deterministic | 55 | 0 | 0 | 57.03% | 57.03% |
| signal | 43 | sampled | 27 | 12 | 31 | 57.03% | 45.31% |
| null | 43 | deterministic | 55 | 0 | 0 | 57.03% | 57.03% |
| null | 43 | sampled | 41 | 6 | 14 | 57.03% | 52.34% |
| signal | 44 | deterministic | 0 | 0 | 10 | 92.19% | 92.19% |
| signal | 44 | sampled | 22 | 12 | 45 | 92.19% | 38.28% |
| null | 44 | deterministic | 59 | 0 | 0 | 53.91% | 53.91% |
| null | 44 | sampled | 25 | 15 | 37 | 53.91% | 39.84% |

## Integrity and interpretation

- Six fresh treatment fits; six model/normalizer pairs at exact endpoints.
- Initial policy weights, initial evaluation traces and exogenous training paths match the paired baseline.
- 12 original baseline streams exactly reproduced before treatment fitting.
- 12 treatment final streams exactly reproduced after model reload.
- All 48 saved streams received economic checks and same-implementation causal action replay.
- Independent numeric review reconciles saved evidence, paired deltas and the unchanged gate.
- Combined registered run and independent review: 1122.455 seconds / 7,200.
- No real-market fitting, protected-data access or production setting change.
- Three seeds and synthetic cues limit inference. Outcomes do not establish BTC profitability.

See [protocol](protocol.md), [progress](progress.md),
[pre-run review](pre_run_review.md), [independent review](independent_review.json)
and [conclusion](conclusion.md).

Read-only verification:

```powershell
python experiments/bridge_entropy.py verify
```
