# Where early WAIT preference comes from on the explicit synthetic cue

The calendar projection is initialized to exactly zero. On mirrored backgrounds the first observation's other numeric fields and initial recurrent state are identical. Therefore all weights downstream of the calendar projection initially receive identical representations for opposite cues. Any change to those weights alone preserves equal outputs for the two signs, but it can immediately change the common WAIT probability. The first weight changes capable of distinguishing the cues pass through the calendar projection. The reward tree independently showed that increasing a common WAIT bias already improves the return of a cue-blind uniform policy.

We reproduced the original first eight native PPO updates on three seeds and crossed initial versus updated calendar weights with initial versus updated remaining policy weights at every update. Each measurement used the same 176 mirrored training starts per seed. We restored all tensors after each diagnostic swap. The unchanged full-weight probe matched every previously saved endpoint exactly (24/24). The use of generated training starts makes this an onset mechanism check for this fixture.

At update eight the table gives mean WAIT probabilities (%) under each swap. The last column gives the full policy's cue-aligned directional probability contrast in percentage points.

| Seed | Initial | Calendar updated only | Remaining weights updated only | Both updated | Direction contrast (pp) |
|---|---:|---:|---:|---:|---:|
| 42 | 33.21897 | 33.21997 | 34.48879 | 34.48847 | +0.000922 |
| 43 | 33.30127 | 33.30158 | 34.54265 | 34.55290 | +0.001524 |
| 44 | 33.29312 | 33.29111 | 33.57498 | 33.60850 | +0.002308 |

Holding the calendar projection at initialization gave exactly zero cue response at all 24 measured endpoints. Comparing the two middle columns with the full column localizes the change in common WAIT preference. The measured swaps intervene on outputs at identical fixed states. They do not estimate the effect of freezing or changing initialization throughout an alternative training run. In particular, remaining weights in these hybrids were learned jointly with the calendar branch.

The evidence establishes an initial asymmetry in which parameters can react to a cue and which can increase WAIT, and measures its expression during early updates. Whether changing how the calendar branch starts rescues the action and economic gate at update 64 remains open. A matched synthetic test changing only its initialization, using the existing three-seed control and the same signal/null and cost gates, would test that causal claim. Before selecting a scale, justify it prospectively in representation units. The observed behavior applies to the planted cue carried exclusively in calendar history. Real markets also have current-bar features and their economic signals need separate evidence.

Internal verification covered the initialized tensors, first-rollout summary, 24 archived behavioral endpoints, and all 96 fixed-input swap records. Total native training work was 12,288 generated transitions, three seeds times eight updates. No market data or market-model changes. See [protocol](plan.md), [code](run.py), [saved swaps](results.json), and [preceding objective audit](../reward_pressure/report.md).
