# Registered comparison conclusion

All six65536step fits completed. Registered run3416.010s; combined independent review3423.621s, below7200s. The unchanged all-seed gate FAILS: seed42 passes, seeds43/44 fail only the sampled maximum-drawdown<=1% criterion. Null controls remain valid.

| Arm | Seed | Deterministic mean net | Sampled mean net | Deterministic DD% | Sampled DD% | Trades det/sample |
|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | 139.06271 | 59.98027 | 0.06714 | 0.89765 | 63/83 |
| null | 42 | 0.00000 | -10.11138 | 0.00000 | 0.83405 | 0/32 |
| signal | 43 | 116.06027 | 60.60232 | 0.47949 | 1.24549 | 59/80 |
| null | 43 | 0.00000 | -0.07683 | 0.00000 | 0.83107 | 0/27 |
| signal | 44 | 128.95550 | 77.90828 | 0.48476 | 1.65818 | 60/83 |
| null | 44 | 0.00000 | -10.67324 | 0.00000 | 1.24549 | 0/19 |

All three signal seeds improve mean net over the paired original baseline in both modes. All six signal streams are positive; deterministic rule capture is100%,95.68%,98.98%; sampled capture39.33%,43.51%,50.28%. These are synthetic account units, not realized BTC trading profits. Each fit has1024entry opportunities,128rollouts and2048Adam steps. No KL-dependent update-count difference explains the contrast.

The controlled intervention supports non-entry actor-surrogate contributions being an impediment to learning on this synthetic bridge at this budget. It does not prove a reward arithmetic bug, the unique cause of historical BTC losses, or transferable market edge. The exact all-eligible installed-PPO parity control and source pins limit accidental implementation differences.

Matched-path decision diagnostics: deterministic argmax accuracy100%,96.875%,99.219%; mean correct probability is only57.90%,59.74%,58.84%. Sampled accuracy54.688%,61.719%,59.375%, with38/38/37 entries on NONE opportunities out of128decisions and2/1/2 wrong-direction choices. Positive matched sampled net42.43/45.83/46.07 is supportive but does not replace the original gate. These errors are a plausible source of remaining sampled losses/risk; aggregate counts do not establish which trades caused maximum drawdown.

## Next justified work

Freeze this candidate and first decompose the two failed sampled drawdown episodes using already saved original-path ledgers and chronology. Reconcile peak/trough net changes, costs and trade events; state explicitly where original streams lack truth/probability telemetry. Use matched diagnostic streams only as supplementary evidence, never substitute their paths. No new fit or entropy change is necessary for that diagnostic. Then register one bounded follow-up if it discriminates a risk/probability-learning hypothesis. Do not relax the1% gate after observing results or promote this as a profitable BTC model.

The broader recovery plan remains pending production-aligned positive-control closure before a matched chronological-development market comparison. No protected-test/September access, collector restart, production modification, live orders or2Mbatch is justified by this result.

## Verification limits

Six saved model/normalizer pairs and94artifact hashes verified. Twelve baseline replays,12zero matches,12final reload streams and48same-environment causal replays recorded. Independent audit reconciled48new ledgers,18references and12matched baselines; gate, deltas, checkpoint recipe/support telemetry and hashes agree. No independent OHLC-to-fill/fee/funding reconstruction; training rollout metadata is reconciled, not independently regenerated. See [independent receipt](independent_review.json).
