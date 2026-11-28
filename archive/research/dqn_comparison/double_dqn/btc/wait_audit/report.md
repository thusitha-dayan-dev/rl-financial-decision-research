# BTC DQN native entry margin and WAIT

All 18 frozen evaluation streams reproduced their original greedy requests, equity, rewards, funding and trade ledgers. Of 2,804 executed entries, 2,547 had 96 bars remaining from the fill; 257 were excluded by the fixed horizon. Each retained case scored both sides from the same account and following execution close. Block 1 set the margin cutoffs; blocks 2 and 3 supplied 1,677 later entries. Counts across costs and seeds can share market timestamps.

| Seed | Costs | Loss-only AUC B2 / B3 | Loss-only among high margin | High-margin mean chosen cash B2 / B3 (USDT) | Accepted cash, both blocks (USDT) |
|---|---|---:|---:|---:|---:|
| 42 | Base | 0.485 / 0.471 | 84/193 | -6.57 / -9.40 | -2963.27 |
| 42 | Stress | 0.524 / 0.484 | 100/198 | -12.09 / -13.90 | -4435.82 |
| 43 | Base | 0.585 / 0.448 | 28/71 | +1.98 / -10.97 | -521.12 |
| 43 | Stress | 0.571 / 0.451 | 43/80 | -4.15 / -16.04 | -1145.89 |
| 44 | Base | 0.624 / 0.525 | 28/76 | -12.28 / -7.22 | -1192.08 |
| 44 | Stress | 0.586 / 0.505 | 39/78 | -19.94 / -10.96 | -1924.33 |

0/12 seed/block/cost combinations meet all directional, uplift, support and cash requirements. Study gate: NO CONSISTENT WAIT FILTER.

High margin is at least the block-1 upper tertile. Accepted cash leaves skipped contributions at zero and sums across separately reset accounts. These are realized single-branch cash amounts, not a sequential veto-policy return. The delayed-entry execution includes costs and funding. The full-policy discounted Q difference and the 96-bar isolated cash label have different targets; ranking here is not an absolute Q calibration test. This conditional diagnostic uses already consumed development periods, does not isolate a causal percentage of BTC losses and cannot prove absence of signal in other inputs.

[Plan](plan.md) · [Statistics including matched random and foregone gains](later_results.csv) · [Scoring](measure.py).
