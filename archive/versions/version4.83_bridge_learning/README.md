# Production-shaped synthetic learning control — complete

Registered gate: **FAIL**.
Signal seed gates: {'42': False, '43': False, '44': False}; null validity: True.
Six fresh flat policies,65536steps each. No custom architecture or market fitting.
Known synthetic cues and clock remain engineering assumptions, not BTC prediction.

## Fixed endpoint results

Net values are simulated USDT per256step episode averaged over32episodes.
Starting equity10000,3x leverage,8%equity allocation. Same registered costs
and next-open production adapter across all arms. Deterministic and sampled
sets differ; their raw gap cannot isolate sampling effects.

| Arm | Seed | Stream | Initial net | Final net | Rule net | Capture | Trades | Max DD |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | -47.7347 | 41.7187 | 139.0627 | 30.0% | 19 | 0.067% |
| signal | 42 | sampled | -11.3622 | -0.1732 | 152.5126 | -0.1% | 78 | 1.243% |
| null | 42 | deterministic | -54.1810 | 0.0000 | 139.0627 | 0.0% | 0 | 0.000% |
| null | 42 | sampled | -11.3622 | -17.6974 | 152.5126 | -11.6% | 54 | 1.245% |
| signal | 43 | deterministic | -47.5416 | 6.5827 | 121.2960 | 5.4% | 3 | 0.067% |
| signal | 43 | sampled | -41.0056 | -23.8006 | 139.2700 | -17.1% | 64 | 1.248% |
| null | 43 | deterministic | -44.9478 | 0.0000 | 121.2960 | 0.0% | 0 | 0.000% |
| null | 43 | sampled | -41.0056 | -23.4135 | 139.2700 | -16.8% | 53 | 1.248% |
| signal | 44 | deterministic | -1.2966 | 107.9918 | 130.2890 | 82.9% | 76 | 0.485% |
| signal | 44 | sampled | -29.0364 | -7.1982 | 154.9340 | -4.6% | 78 | 1.655% |
| null | 44 | deterministic | -0.3858 | 0.0000 | 130.2890 | 0.0% | 0 | 0.000% |
| null | 44 | sampled | -29.0364 | -15.5253 | 154.9340 | -10.0% | 63 | 1.655% |

## Cost and decision totals

Totals across32episodes. Gross includes execution spread/slippage. Clock
blocked requests still enter PPO rollouts but never become orders. Each
fit has1024clock opportunities, not4096as in v4.80; results are not a
one-variable estimate against that earlier fixture.

| Arm | Seed | Stream | Gross | Fees | Funding | Long / short | Eligible | Clock blocked | Occupied | Cooldown |
|---|---:|---|---:|---:|---:|---|---:|---:|---:|---:|
| signal | 42 | deterministic | 1368.199 | 32.004 | 1.198 | 12 / 7 | 128 | 72 | 0 | 0 |
| signal | 42 | sampled | 159.633 | 166.642 | -1.465 | 36 / 42 | 128 | 4835 | 0 | 0 |
| null | 42 | deterministic | 0.000 | 0.000 | 0.000 | 0 / 0 | 128 | 0 | 0 | 0 |
| null | 42 | sampled | -448.795 | 118.986 | -1.464 | 24 / 30 | 128 | 3853 | 0 | 0 |
| signal | 43 | deterministic | 215.939 | 5.054 | 0.239 | 2 / 1 | 128 | 5 | 0 | 0 |
| signal | 43 | sampled | -619.001 | 141.193 | 1.425 | 35 / 29 | 128 | 4754 | 0 | 0 |
| null | 43 | deterministic | 0.000 | 0.000 | 0.000 | 0 / 0 | 128 | 89 | 0 | 0 |
| null | 43 | sampled | -631.787 | 117.704 | -0.258 | 26 / 27 | 128 | 4534 | 0 | 0 |
| signal | 44 | deterministic | 3594.990 | 140.718 | -1.464 | 35 / 41 | 128 | 4565 | 0 | 0 |
| signal | 44 | sampled | -60.288 | 167.653 | 2.403 | 44 / 34 | 128 | 5332 | 0 | 0 |
| null | 44 | deterministic | 0.000 | 0.000 | 0.000 | 0 / 0 | 128 | 37 | 0 | 0 |
| null | 44 | sampled | -359.076 | 137.497 | 0.236 | 32 / 31 | 128 | 5093 | 0 | 0 |

## Reference controls

| Seed | Stream | Signal net | Null net | HOLD net | Signal trades |
|---|---|---:|---:|---:|---:|
| 42 | deterministic | 139.0627 | -27.7806 | 0.0000 | 63 |
| 42 | sampled | 152.5126 | -23.0058 | 0.0000 | 69 |
| 43 | deterministic | 121.2960 | -37.4065 | 0.0000 | 55 |
| 43 | sampled | 139.2700 | -29.0341 | 0.0000 | 63 |
| 44 | deterministic | 130.2890 | -41.9598 | 0.0000 | 59 |
| 44 | sampled | 154.9340 | -11.2702 | 0.0000 | 70 |

## Integrity and limitations

- 464 full-suite tests passed before launch; independent pre-fit review completed.
- Six exact model/normalizer endpoints;12final evaluation streams exactly reproduced after reload.
- 42 saved reference/zero/final streams received causal action replay in the same environment.
- Independent numeric review reconciles saved-ledger economics to every summary and final gate.
- Source/runtime/artifact pins, initial weights and paired training paths checked.
- Combined active work: 1077.767s within7200s.
- Generated parquet only; integrity checks also hash preserved historical artifacts.

Same-implementation replay is not independent execution modeling. The independent
review has its own stated scope/limits. Cue generation deliberately supplies a known
edge; real feature generalization, live-state parity, fills and BTC profitability
remain unproven. Source accounts retain finite horizon and unobserved stop details.

See [protocol](protocol.md), [pre-fit review](pre_fit_review.md),
[execution ledger](progress.md), [review closure](review.md) and
[conclusion / next diagnostic](conclusion.md).

Read-only verification:
```powershell
python experiments/bridge_learning_gate.py verify
```
