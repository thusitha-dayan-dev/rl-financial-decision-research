# Separate entry and side decisions did not recover the planted rule

Zero of three factorized PPO seeds passed. The three new policies and their three retained native controls chose WAIT on all 288 first charts per model and took zero trades. Signal and null average net were both zero under base and stress costs. Each seed's three fresh banks had 0/24 fully correct mirrored backgrounds. Each new fit completed 64 updates and 32,768 generated transitions on CUDA.

| Seed | Mean trade probability on fresh starts, factorized / control | Conditional side correct, factorized | Mirrored pairs correct using only the side branch |
|---|---:|---:|---:|
| 42 | 1.009% / 0.719% | 144/288 | 0/72 |
| 43 | 0.958% / 1.555% | 144/288 | 0/72 |
| 44 | 0.646% / 0.983% | 144/288 | 0/72 |

The descriptive branch readout removed WAIT from the ranking and inspected the conditional side on the same states. All three native controls also scored 144/288 with zero correct pairs and no ties. This gives no evidence of a correct deterministic direction decision hidden behind a conservative entry gate. It does not test all information in the latent representations.

Only the final distribution was reparameterized. Two affine scores determine entry log-odds and a third determines the conditional side. The environment still receives one of three actions drawn from their joint distribution. The native PPO likelihood, entropy, rewards, observations, costs and backbone were retained. The signed pattern input was computed from past candles in both arms. No oracle action labels or wrong-entry gradient mask influenced optimization. The seed-specific backbone and pre-conversion tensors matched the archived initialization, and there were 387 trainable head scalars in both arms. Initial joint probabilities need not be exactly identical after conversion. Adam also operates in the new head coordinates.

**Verification and decision.** The saved readout checked the three paired seeds' checkpoint and scaler identities at updates 32 and 64, 144 distinct fresh signed history vectors disjoint from the previous fresh banks, 6,912 full fresh evaluation episodes, signal/null action agreement, paired counts and unchanged gates. All joint actions from the additional frozen probability readout reproduced the saved first actions. Internal verification passed. Reject this head formulation as a reason to run a BTC comparison. The earlier wrong-entry gradient intervention used the known planted direction to select training rows and remains a separate result. Its conditional success does not carry over to this ordinary PPO objective solely by separating the decisions. No production or reward change is supported by this comparison.

[Prospective protocol](plan.md) · [Policy](policy.py) · [Training](run.py) · [Fresh economic results](summary.json) · [Frozen branch readout](branches.json)
