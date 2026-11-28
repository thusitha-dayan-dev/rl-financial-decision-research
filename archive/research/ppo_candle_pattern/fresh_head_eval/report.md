# Generalization of the frozen synthetic policies

The seed-43 treatment policy met the original 18/24 mirrored-pair and economic criteria on all three new generated banks. Seed 44 passed two banks. Seed 42 always chose LONG. All three native controls always chose WAIT. The consistent all-training-seed criterion remains unmet.

| Frozen policy | Correct pairs on the three banks (out of 24 each) | Banks passing | Signal net base / stress | Null net base / stress |
|---|---|---:|---:|---:|
| Native, each of 42/43/44 | 0 / 0 / 0 | 0/3 | 0 / 0 | 0 / 0 |
| Head omission 42 | 0 / 0 / 0 | 0/3 | −8.87 / −15.32 | −8.87 / −15.32 |
| Head omission 43 | 19 / 21 / 20 | 3/3 | +34.73 / +28.26 | −8.88 / −15.35 |
| Head omission 44 | 18 / 18 / 13 | 2/3 | +26.55 / +20.06 | −8.88 / −15.37 |

Cash is mean simulated USDT per episode, equally weighted across banks. Each bank has four episodes per background, with mirrored cues and balanced null outcomes. A correct pair requires both signs and both coin copies correct. At the same costs, the learned directions of seeds 43 and 44 produced positive net on the signal banks on average and lost net when the cue carried no information. Seed 43 has now passed the original fit-excluded development bank and each of the three newly fixed banks. This addresses generalization across background draws within this generator. It does not establish consistent learning across training initializations or market predictability.

The economic reward, fees and slippage were identical between control and treatment. The preceding training intervention blocked one direct actor-gradient path from wrong-direction first requests to the action head, using knowledge of the planted rule. In the preceding exhaustive fixture arithmetic, WAIT returned zero, unconditioned random requests lost cash and the correct first request earned positive cash after costs. A policy can therefore improve by learning to abstain before learning to discriminate cues. The present evaluation supplies no estimate of the effect of lowering a reward penalty.

All six verified update-64 model/scaler pairs were frozen. Three prespecified RNG seeds yielded 72 backgrounds and 144 distinct signed history vectors. Each model completed signal and null evaluation at both costs, 6,912 episodes total. Signal/null first actions matched within each bank and cost. The saved readout reconstructed all paired counts and classifications, checked model/scaler identities and averaged saved cash results. Internal verification passed.

**Decision.** Close the fresh-background question for these policies. Seed 43’s conditional behavior reproduced on every fresh bank. The remaining limit is reproducibility across training seeds with privileged gradient routing. Preserve the economic reward and withhold transfer to BTC on this evidence.

[Plan](plan.md) · [Evaluation](run.py) · [Saved readout](readout.py) · [Results](summary.json) · [Reward arithmetic](../reward_pressure/report.md)
