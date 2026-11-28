# Frozen bridge decision diagnostic — complete

All 24 streams completed without fitting. All 12 deterministic zero/final
streams exactly reproduce v4.83 arrays and normalized-observation hashes.
Deterministic and sampled policies use identical exogenous paths here.
Action-dependent account and recurrent histories can still differ.

## Returns and cue decisions

Net is simulated USDT per 256-step episode, averaged over 32 episodes.
Each stream has 128 entry opportunities. Accuracy below refers to hidden
class, with NONE/HOLD treated as the correct class-0 decision. Null visible
cues are independent of that class. No promotion gate is defined here.

| Arm | Seed | Policy | Mode | Mean net | Trades | Max DD | Argmax accuracy | Mean correct probability | Selected accuracy |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | zero | deterministic | -47.7347 | 120 | 1.658% | 30.5% | 33.3% | 30.5% |
| signal | 42 | zero | sampled | -29.3079 | 87 | 1.655% | 27.3% | 33.3% | 32.0% |
| signal | 42 | final | deterministic | 41.7187 | 19 | 0.067% | 65.6% | 38.1% | 65.6% |
| signal | 42 | final | sampled | -0.5225 | 81 | 1.248% | 65.6% | 38.1% | 40.6% |
| null | 42 | zero | deterministic | -54.1810 | 125 | 1.661% | 25.8% | 33.3% | 25.8% |
| null | 42 | zero | sampled | -29.3079 | 87 | 1.655% | 26.6% | 33.3% | 32.0% |
| null | 42 | final | deterministic | 0.0000 | 0 | 0.000% | 50.8% | 39.9% | 50.8% |
| null | 42 | final | sampled | -18.2945 | 57 | 1.245% | 50.8% | 39.9% | 40.6% |
| signal | 43 | zero | deterministic | -47.5416 | 122 | 1.661% | 25.8% | 33.3% | 25.8% |
| signal | 43 | zero | sampled | -42.1928 | 78 | 1.652% | 25.8% | 33.3% | 34.4% |
| signal | 43 | final | deterministic | 6.5827 | 3 | 0.067% | 59.4% | 39.0% | 59.4% |
| signal | 43 | final | sampled | -29.1526 | 68 | 1.315% | 59.4% | 39.1% | 41.4% |
| null | 43 | zero | deterministic | -44.9478 | 120 | 1.661% | 28.9% | 33.3% | 28.9% |
| null | 43 | zero | sampled | -42.1928 | 78 | 1.652% | 29.7% | 33.3% | 34.4% |
| null | 43 | final | deterministic | 0.0000 | 0 | 0.000% | 57.0% | 41.4% | 57.0% |
| null | 43 | final | sampled | -28.4101 | 54 | 1.243% | 57.0% | 41.5% | 43.8% |
| signal | 44 | zero | deterministic | -1.2966 | 1 | 0.415% | 53.9% | 33.3% | 53.9% |
| signal | 44 | zero | sampled | -36.5804 | 82 | 1.655% | 53.9% | 33.3% | 34.4% |
| signal | 44 | final | deterministic | 107.9918 | 76 | 0.485% | 86.7% | 36.4% | 86.7% |
| signal | 44 | final | sampled | -19.1391 | 82 | 1.655% | 89.1% | 36.4% | 38.3% |
| null | 44 | zero | deterministic | -0.3858 | 3 | 0.415% | 53.1% | 33.3% | 53.1% |
| null | 44 | zero | sampled | -36.5804 | 82 | 1.655% | 52.3% | 33.3% | 34.4% |
| null | 44 | final | deterministic | 0.0000 | 0 | 0.000% | 53.9% | 35.8% | 53.9% |
| null | 44 | final | sampled | -30.9822 | 75 | 1.661% | 53.9% | 35.8% | 37.5% |

## Final signal distributions at entry opportunities

Rows are conditioned on supplied true cue; probabilities average the
actual visited histories. NONE, LONG and SHORT correspond to 0, 1, 2.

| Seed | Mode | Cue | Count | P(HOLD) | P(LONG) | P(SHORT) |
|---:|---|---|---:|---:|---:|---:|
| 42 | deterministic | NONE | 65 | 40.0% | 33.8% | 26.2% |
| 42 | deterministic | LONG | 33 | 38.1% | 38.0% | 23.9% |
| 42 | deterministic | SHORT | 30 | 37.5% | 28.3% | 34.2% |
| 42 | sampled | NONE | 65 | 40.0% | 33.8% | 26.2% |
| 42 | sampled | LONG | 33 | 38.1% | 37.9% | 23.9% |
| 42 | sampled | SHORT | 30 | 37.6% | 28.2% | 34.2% |
| 43 | deterministic | NONE | 73 | 43.2% | 30.2% | 26.6% |
| 43 | deterministic | LONG | 33 | 41.1% | 34.5% | 24.4% |
| 43 | deterministic | SHORT | 22 | 40.4% | 27.6% | 32.0% |
| 43 | sampled | NONE | 73 | 43.3% | 30.2% | 26.4% |
| 43 | sampled | LONG | 33 | 41.2% | 34.5% | 24.3% |
| 43 | sampled | SHORT | 22 | 40.4% | 27.6% | 32.0% |
| 44 | deterministic | NONE | 69 | 34.2% | 32.9% | 32.9% |
| 44 | deterministic | LONG | 31 | 34.8% | 37.5% | 27.7% |
| 44 | deterministic | SHORT | 28 | 31.8% | 27.7% | 40.5% |
| 44 | sampled | NONE | 69 | 34.2% | 32.9% | 32.9% |
| 44 | sampled | LONG | 31 | 34.8% | 37.5% | 27.7% |
| 44 | sampled | SHORT | 28 | 31.8% | 27.7% | 40.5% |

## Selected mistakes and cost totals

Missed means HOLD on a directional cue; wrong means the opposite direction.
NONE entries means entering either direction on a NONE block. Monetary
totals cover all 32 episodes; gross already includes execution friction.

| Arm | Seed | Mode | Missed | Wrong | NONE entries | Gross | Fees | Funding |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | 44 | 0 | 0 | 1368.199 | 32.004 | 1.198 |
| signal | 42 | sampled | 25 | 8 | 43 | 159.597 | 172.725 | 3.591 |
| null | 42 | deterministic | 63 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| null | 42 | sampled | 35 | 12 | 29 | -457.563 | 125.237 | 2.623 |
| signal | 43 | deterministic | 52 | 0 | 0 | 215.939 | 5.054 | 0.239 |
| signal | 43 | sampled | 24 | 14 | 37 | -779.196 | 150.845 | 2.842 |
| null | 43 | deterministic | 55 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| null | 43 | sampled | 30 | 13 | 29 | -786.344 | 120.879 | 1.900 |
| signal | 44 | deterministic | 0 | 0 | 17 | 3594.990 | 140.718 | -1.464 |
| signal | 44 | sampled | 22 | 12 | 45 | -434.842 | 178.575 | -0.967 |
| null | 44 | deterministic | 59 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| null | 44 | sampled | 24 | 16 | 40 | -826.195 | 165.967 | -0.730 |

## Verification and limits

- 468 software tests passed before run; independent pre-run review completed.
- Source, parent artifact and pair fingerprints checked; no optimizer steps.
- Policy tensors and RMS remain unchanged; actual episode starts drive LSTM resets.
- Independent numeric review reconciles all saved summaries and provides class entropy and error probability mass.
- Block net/gross/fees/funding sum to episode totals. Outcomes are selected-action results, not counterfactual values.
- Same-path evaluation controls exogenous path differences; one sampling realization per seed is not a population estimate.
- This synthetic diagnosis does not establish a production bug, an entropy intervention effect or BTC profitability.

See [conclusion](conclusion.md), [protocol](protocol.md),
[pre-run review](pre_run_review.md), [independent receipt](independent_review.json)
and [execution ledger](progress.md).

Read-only verification:

```powershell
python experiments/bridge_decisions.py verify
```
