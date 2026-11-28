# Learning when to reverse a side and when to abstain

A simple action-value predictor can distinguish the two decisions on an intentionally identifiable synthetic task. Its decisions use historical candles alone. Fit targets are the three simulated terminal cash outcomes for the same first observation, holding later requests at WAIT. The highest estimated net side competes with a zero-cash WAIT. All costs and the native equity reward remain in the simulator. This is a nearest-neighbour predictor with retrospective simulator feedback, not an improved PPO checkpoint. It needs branch feedback that ordinary on-policy PPO does not collect.

**First comparison.** The fit bank had 64 backgrounds, including 27 for which neither side paid. Across 72 new backgrounds the last-eight-close positive control fully reversed correctly on 32/32 moving backgrounds and fully abstained on 35/40 no-edge backgrounds. Its third bank had 8/11 complete skips (72.7%), below the 75% requirement. Frozen native extractor states scored 18/32, 25/32 and 26/32 trade-worthy pairs for seeds 42, 43 and 44, respectively. Each scored 0/40 complete skip pairs. This is about the fixed five-neighbour readout of those states, not absence of recoverable information from the network. The five false-entry backgrounds for raw closes had past excursions 2.437–2.493%, between the largest flat fit example (2.427%) and the first directional fit example (2.509%). The fixture assigns a moving outcome above the planted 2.5% boundary. The predictor never received that boundary.

**Fresh selective check.** Fix the same mean prediction and same five fit neighbours, but enter only if all five had greater net than WAIT for the chosen side. No fitting or selection used the three new banks. Both rules passed every fresh bank at both costs. Counts require all four mirrored/coin cases correct within a background.

| Rule on the three further banks | Trade-worthy correct | No-edge correctly skipped | Signal net base / stress | Null net base / stress |
|---|---:|---:|---:|---:|
| Mean cash | 38/38 | 32/34 | +22.32 / +18.73 | −4.93 / −8.53 |
| Agreement before entry | 35/38 | 34/34 | +20.68 / +17.53 | −4.32 / −7.47 |

Net is simulated USDT per episode, equally weighted across banks. Agreement avoided two false-entry backgrounds but skipped three profitable backgrounds. It reduced signal net at both costs. The original mean readout still has its first-stage bank failure. The agreement rule has only the three prospective follow-up banks.

**Scope and decision.** The eight-close input was chosen because this generator plants the directional cue and amplitude there. The exercise demonstrates the proposed learning target under a known causal input and a common fixed continuation. The null preserves the past and the no-edge regime and severs direction predictability. Evaluation choices were saved before branch scoring. The predictor uses no future observations when deciding, although fitting requires historical simulated paths for all three alternative actions. The fixed continuation values are not optimal RL Q-values. Existing BTC stateful probes already used related alternative returns and did not establish profitable choices. Do not transplant the planted boundary, the agreement rule or claims of market profitability into BTC.

The saved-array check reconstructed all first-stage choices, support gates and cash rows with NumPy. Follow-up decisions, cash and paired counts were separately reconciled from saved arrays. Initial setup stopped before saving any fit targets due to float32 arithmetic in the reward check; a higher-precision computation passed at the original tolerance. Prior design receipt is preserved. No market replay, PPO fit or weight changes were used.

[First design](plan.md) · [First results](output/result.json) · [Fresh design](guard_plan.md) · [Fresh results](agreement/result.json) · [Prior BTC comparison](../stateful_run/report.md)
