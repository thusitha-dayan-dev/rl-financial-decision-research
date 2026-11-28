# Eight-hour direct PPO history comparison, final readout

**NO_CONSISTENT_IMPROVEMENT.** Six fits reached 1,048,576 transitions and 64 PPO updates apiece. All 36 deterministic streams reached their registered horizons and support floors. All 36 net totals were negative. Each row below pools 57 separately capitalized mandates over three reused chronological development blocks.

| Seed | Costs | Control net USDT | History net USDT | Δ USDT | Trades control → history | Worst DD % control → history | Blocks passing log margin |
|---:|---|---:|---:|---:|---:|---:|---:|
| 42 | Base | -3,276.85 | -3,814.63 | -537.78 | 776 → 670 | 3.46 → 3.77 | 0/3 |
| 42 | Stress | -7,417.09 | -6,327.58 | +1,089.51 | 788 → 675 | 4.55 → 4.00 | 2/3 |
| 43 | Base | -4,541.54 | -4,183.25 | +358.29 | 797 → 711 | 4.58 → 2.88 | 2/3 |
| 43 | Stress | -7,997.08 | -6,164.94 | +1,832.14 | 803 → 717 | 4.95 → 3.25 | 3/3 |
| 44 | Base | -3,903.16 | -4,301.36 | -398.20 | 790 → 702 | 3.25 → 3.29 | 1/3 |
| 44 | Stress | -7,837.86 | -6,504.87 | +1,332.99 | 804 → 706 | 4.41 → 3.77 | 1/3 |

Aggregate history-minus-control cash improved for every seed under stress and only seed 43 at base cost. History traded less in all six pairs. For seed 44 under stress, a large gain in block 1 outweighed losses relative to control in blocks 2 and 3. Only one block cleared the relative log-growth margin. The registered gate requires at least two per seed/cost and positive mean gain above the margin with drawdown control. Relative pass pairs were 42/stress, 43/base and 43/stress. Changes in turnover, entries and exposure occurred together. Profitability and independent transfer remain unestablished.

Primary saved verification reconciled 684 stored mandates, including action/equity/reward/funding arrays, trade ledgers, totals, saved fit/normalizer hashes, paired initialization/reset prefix receipts and the decision. The first recovery repeat is counted once in scientific outcomes and once separately in compute usage, for 6,992,896 cumulative transitions. No independent re-training or independent review was performed. [Verification and full cash components](verified_final_readout.json) · [Per-block economic metrics](run/result.json) · [Criteria](protocol.md)

Next decision: use the current-only short-term PPO input for both sides of the 28-completed-day comparison. The common 82 features retain their existing higher-timeframe indicators and LSTM. The daily path is the single treatment. The optional matched 672-hour detail is a later separate contrast. Calendar input tests are complete; the calendar budget, serial execution/readout and launch remain separate work.
