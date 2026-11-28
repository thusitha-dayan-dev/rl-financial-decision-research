# First-decision direction ranking

All six final explicit-cue policies ranked a single trade direction first among LONG and SHORT on every chart. WAIT ranked above both on all charts. Ignoring WAIT therefore yields 48 correct directions out of 96 balanced first observations per checkpoint. All six fail to switch correctly on any mirrored background. Seed 43 favored LONG, seeds 42 and 44 favored SHORT under both initializations.

| Checkpoint | LONG / SHORT ranked higher | Correct | Correct pairs | Median absolute background bias | Median absolute cue contrast |
|---|---:|---:|---:|---:|---:|
| zero_42 | 0 / 96 | 48/96 | 0/24 | 0.00589418 | 6.79493e-06 |
| zero_43 | 96 / 0 | 48/96 | 0/24 | 1.13012 | 0.000760674 |
| zero_44 | 0 / 96 | 48/96 | 0/24 | 0.510261 | 0.000193596 |
| native_42 | 0 / 96 | 48/96 | 0/24 | 0.196503 | 4.99487e-05 |
| native_43 | 96 / 0 | 48/96 | 0/24 | 1.04064 | 0.00144815 |
| native_44 | 0 / 96 | 48/96 | 0/24 | 0.544154 | 8.73804e-05 |

For the same background let d+ and d− be the LONG-minus-SHORT logit differences for the two cues. The bias is (d+ + d−)/2 and the contrast is (d+ − d−)/2. A correct switch requires contrast > |bias|. The table reports separate medians over 24 backgrounds. Small probability shifts can also reflect a common change in trading probability. Ranking the two trade logits directly avoids that ambiguity.

The six frozen actors/scalers were loaded on CUDA and evaluated at reset on 24 previously used synthetic development backgrounds (96 cases including coin copies). Full argmax actions, mean WAIT probability and mean signed probability shifts reproduced the archived first-decision measurements. Tensor and checkpoint identities were checked. Internal saved-array reconciliation confirmed every directional count. Zero new fits or market observations.

This resolves the immediate decision-level mechanism on these endpoints. Removing WAIT alone would leave a constant directional ranking. The origin of the directional bias over the training trajectory and its economic relevance on BTC remain open. Close the WAIT-only endpoint question and retain the matched market readout as the current market decision. [Measurement](run.py) · [Saved gaps](results.json) · [Initialization comparison](../calendar_init/report.md).
