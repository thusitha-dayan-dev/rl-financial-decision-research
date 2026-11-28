# Matched BTC, ETH and SOL RecurrentPPO results

10 November 2026. Nine independent policies completed 1,048,576 transitions and 64 updates each. All 54 deterministic streams completed 19 separately reset mandates of 1,024 steps. Every stream had sufficient trades and negative net P&L. Cash HOLD returned zero.

## Market results

Amounts are USDT per mandate except trades (total) and drawdown (worst stream). Each row covers 171 mandates. Net comes from equity. Executed gross includes spread and slippage; the slippage column shows a cost already in gross.

| Market | Costs | Trades | Executed gross | Fees | Signed funding cost | Recorded slippage | Net | Worst DD |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTCUSDT | Base | 1,729 | -32.12 | 22.51 | -0.29 | 30.43 | -54.35 | 3.93% |
| BTCUSDT | Stress | 1,754 | -82.57 | 22.99 | -0.23 | 63.06 | -105.33 | 5.82% |
| ETHUSDT | Base | 2,241 | -59.08 | 29.04 | +0.02 | 39.30 | -88.14 | 5.77% |
| ETHUSDT | Stress | 2,268 | -114.89 | 29.51 | -0.01 | 80.66 | -144.38 | 5.31% |
| SOLUSDT | Base | 2,379 | -68.01 | 30.43 | -1.14 | 40.48 | -97.30 | 10.81% |
| SOLUSDT | Stress | 2,380 | -131.82 | 30.64 | -1.15 | 82.78 | -161.31 | 11.19% |

## Mean net by seed

USDT per mandate, averaged over three later blocks (57 mandates per seed and cost).

| Market | Seed | Base | Stress |
|---|---:|---:|---:|
| BTCUSDT | 42 | -48.96 | -89.12 |
| BTCUSDT | 43 | -62.92 | -126.33 |
| BTCUSDT | 44 | -51.16 | -100.53 |
| ETHUSDT | 42 | -90.86 | -156.63 |
| ETHUSDT | 43 | -90.08 | -145.59 |
| ETHUSDT | 44 | -83.48 | -130.93 |
| SOLUSDT | 42 | -67.81 | -141.70 |
| SOLUSDT | 43 | -90.47 | -163.80 |
| SOLUSDT | 44 | -133.63 | -178.41 |

## Decision

BTC had the smallest average loss in each seed under both costs. Individual blocks varied. Gross was negative before explicit fees and funding. Shared development dates and simulated execution assumptions limit generalization. The cause of the losses remains open.

Close the comparison and retain all nine references. ETH and SOL both received NO_CONSISTENT_IMPROVEMENT. All three absolute gates failed. Further market fitting requires a distinct economic hypothesis. The separate synthetic action result does not identify the cause of these losses.

The registered saved-only readout reproduced the complete result exactly, including paired initialization, common reset ordinals, stream metrics and original gates. [All seed/block/cost results](../matched_run/result.json) · [Protocol](../protocol.md) · [Completion](../matched_run/status.json) · [Prior document identities](baseline/mapping.json).
