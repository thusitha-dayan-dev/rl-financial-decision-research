# Equal continuation to update 2,560

Extra updates improved abstention under both targets. At equal budget the best-trade versus WAIT target correctly skipped more losing charts for all three seeds and retained every profitable ENTER. Each seed still missed the prespecified requirement on at least one evaluation bank.

Each row uses the same 164 no-edge and 124 profitable evaluation charts. The first two columns show entirely correct WAIT groups at the two endpoints. Each of the 41 groups contains four charts.

| Target and seed | WAIT groups at 1,280 | WAIT groups at 2,560 | Correct WAIT charts at 2,560 | Correct ENTER charts | Banks passing both floors |
|---|---:|---:|---:|---:|---:|
| Summed 42 | 0 | 8 | 58/164 | 124/124 | 0/3 |
| Summed 43 | 0 | 17 | 76/164 | 124/124 | 0/3 |
| Summed 44 | 0 | 16 | 74/164 | 124/124 | 0/3 |
| Best trade 42 | 0 | 20 | 90/164 | 124/124 | 1/3 |
| Best trade 43 | 1 | 31 | 124/164 | 124/124 | 2/3 |
| Best trade 44 | 0 | 31 | 124/164 | 124/124 | 2/3 |

![Group-level WAIT decisions at both endpoints](comparison.png)

At the final endpoint each seed retained all 31 profitable groups under both targets. Correct WAIT groups by bank were 1/11, 4/17 and 3/13 for summed seed 42, 1/11, 9/17 and 7/13 for summed seed 43, and 1/11, 9/17 and 6/13 for summed seed 44. Best-trade seed 42 reached 1/11, 9/17 and 10/13. Best-trade seeds 43 and 44 each reached 7/11, 13/17 and 11/13. The gate requires at least 75% in both classes in every bank. Pooling the last two seeds' individual results across banks gives each 31/41 correct WAIT groups but conceals the first-bank shortfall. The final fit WAIT counts were 30, 46 and 44 of 108 for summed targets and 52, 72 and 70 for best-trade targets.

**Where the misses occurred.** We inspected the known fixture amplitude after scoring. For the first bank, the seven no-edge groups that seeds 43 and 44 each skipped completely had amplitudes of 1.868–2.184%. The four groups with at least one erroneous entry had amplitudes of 2.227–2.499%, below the generator's 2.5% trade boundary. Amplitude was measured as 100 times the maximum absolute relative close move across the eight input closes. This describes the saved cases and does not establish a precise learned cutoff or the cause of the errors.

**Scope and next decision.** The comparison used six actor copies restored with their Adam state, 1,280 additional full-batch supervised updates apiece, and the same fit rows, reused development banks and fixed entry threshold of 0.50. It assesses participation only. Internal checks verified all six starting checkpoints, restored probabilities on each bank, Adam counters at 2,560, fixed labels and saved output hashes. The target and additional budget warrant a frozen, synthetic boundary check before another fit. On new paired charts, vary amplitude across the known boundary in both directions, measure each frozen actor's entry probability and decision, and distinguish early entry from sensitivity to direction. The project has separate evidence requirements for market transfer.
