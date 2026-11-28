# Completed entropy comparison review

All six final model/normalizer pairs, recipe fields, endpoint and result fingerprints were verified. Each final snapshot is at 2,015,232 steps. No cell resumed from a checkpoint; four scheduled cooling breaks completed. Test-set performance was not evaluated.

## Final validation

| Seed | Entropy .03 return | Entropy .003 return | Difference (pp) |
|---|---:|---:|---:|
| 42 | -14.849% | -11.730% | +3.119 |
| 43 | -23.887% | -26.562% | -2.675 |
| 44 | -31.246% | -32.199% | -0.953 |

Mean return, entropy 0.03: -23.327%.

Mean return, entropy 0.003: -23.497%.

Lower entropy improved one seed and worsened two. This batch does not support adopting .003 as a reliable improvement or as a profitability fix. Three seeds on one repeatedly inspected validation period cannot establish statistical equivalence or generalization. The historical baseline runtime was not originally recorded.

## Final trade behavior

| Cell | Long trades / net PnL | Short trades / net PnL | Mean net PnL per trade |
|---|---:|---:|---:|
| ent0p003_seed42 | 345 / $-1172.98 | 0 / $0.00 | $-3.400 |
| ent0p03_seed42 | 190 / $-1055.72 | 285 / $-429.16 | $-3.126 |
| ent0p003_seed43 | 288 / $-1233.05 | 312 / $-1423.15 | $-4.427 |
| ent0p03_seed43 | 197 / $-819.21 | 225 / $-1569.49 | $-5.660 |
| ent0p003_seed44 | 323 / $-1255.03 | 278 / $-1964.84 | $-5.358 |
| ent0p03_seed44 | 257 / $-1594.75 | 323 / $-1529.81 | $-5.387 |

Only .003/seed42 had zero short exposure; the other five final policies used both sides. This rejects the claim that all agents are unable to short, but does not explain seed42 action preferences. All final models have negative mean net trade PnL and profit factors below one.

## Checkpoint behavior

All 48 scheduled real-cost validation checkpoints were negative. The least negative was .003/seed42 at 500k (-1.993%); its final return was -11.730%. That run increased from 166 to 345 trades. The baseline seed42 comparison has fewer final trades with lower entropy (475 to 345), but mean net PnL per trade worsened from -$3.126 to -$3.400. Better total return there is not evidence of improved per-trade quality. These are descriptive comparisons with differing trajectories, not causal decompositions.

Several zero-execution-friction diagnostics are positive while their real-cost counterparts are negative. These diagnostics retain funding and change the policy/account trajectory; their return difference is not an exact cost decomposition. Slippage is already included in execution prices and must not be deducted again from net PnL.

## Next diagnostic priority

1. Compare saved 500k and final .003/seed42 policies on identical training-only decision states: entry eligibility, action probabilities, value estimates and matched long/short net outcomes. Separate changing state visitation from changing policy preferences. Use existing validation traces descriptively; do not tune a threshold on them.
2. Check whether increased entry frequency selects additional negative-net-payoff opportunities. Use matched frozen-state counterfactuals, realistic costs/funding and train-only calibration before considering an entry gate. Existing prior probes found no robust confidence/ATR improvement, so do not repeat those unchanged.
3. Compare the current action/reward/evaluation design with published crypto RL baselines before proposing another long training intervention. Preserve the held-out test for a frozen decision.

Do not change production entropy, reward, data, or launch another 2M run solely on this batch. The next step is diagnosis using saved artifacts, not assuming that all losses share one code bug.
