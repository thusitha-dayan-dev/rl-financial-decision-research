# Does emphasizing premature entries improve the WAIT decision?

Double weight improved boundary WAIT decisions for all three seeds on previously unseen synthetic amplitudes. Every profitable pair retained ENTER in both conditions. Only seed 44 passed the preregistered criterion in every bank, so the all-seed promotion criterion failed.

Both copies of each best-trade actor started from its update-2,560 weights and Adam state and received 1,280 additional full-batch supervised updates. The treatment gave twice the original relative weight to 36 fit charts (nine groups) identified before fitting. Each seed was scored on the same 144 new amplitude pairs, with 48 pairs per bank. A pair counts as correct only if both candle orders select the right binary action.

| Seed | Boundary WAIT pairs out of 36, control → double | All WAIT pairs out of 72, control → double | Profitable ENTER pairs out of 72, control → double | Treatment banks meeting both 75% floors |
|---|---:|---:|---:|---:|
| 42 | 5 → 18 | 41 → 54 | 72 → 72 | 2/3 |
| 43 | 4 → 16 | 40 → 52 | 72 → 72 | 2/3 |
| 44 | 6 → 19 | 42 → 55 | 72 → 72 | 3/3 |

Bank 2 was decisive. Seed 42 skipped 17 of its 24 no-edge pairs, seed 43 skipped 16 and seed 44 skipped 18. The minimum was 18, decided before scoring. Profitable ENTER means opening a trade was warranted in the fixture. Choosing LONG versus SHORT and account returns were outside the test.

![Uniform and double weighting on new amplitude pairs](comparison.png)

On the 256 fit rows, the three controls skipped 78, 76 and 80 of 108 losing charts. Each treatment skipped 88 and retained all 148 profitable entries. As a descriptive check after scoring, seven of the 36 new near-boundary amplitudes lay between the largest losing fit amplitude (2.4269%) and the fixture boundary (2.50%). No actor skipped both mirror orders on any of those seven. Across the other 29 near-boundary pairs the treatments still missed 11, 13 and 10 pairs. Both the number of distinct fit examples and the remaining error on the sampled range matter.

**Decision.** Retain the improvement as evidence that relative training weights affect entry selection in this fixture. The single tested weight was insufficient for consistent promotion. Another useful comparison would isolate fit coverage with equal-size fit sets, holding weights, compute and a newly frozen evaluation set fixed. The current result gives no basis for changing BTC reward or production policies.

Internal checks verified predecessor hashes, pairwise identical checkpoint origins, loaded Adam states, frozen masks, novel inputs, per-parameter final counters, and saved decisions. Six supervised copies, 7,680 additional updates, zero PPO or environment steps. The fixed evaluation distribution deliberately oversamples the boundary; paired counts describe this design. [Protocol](plan.md) · [Bank scores](results.json).
