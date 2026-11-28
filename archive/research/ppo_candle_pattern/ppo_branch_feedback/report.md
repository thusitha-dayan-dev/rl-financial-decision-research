# PPO with retrospective branch-cash feedback on a known pattern

All six GPU fits and the fresh deterministic evaluations completed. Zero of three auxiliary-feedback policies passed. PPO learned to change its participation on fit backgrounds, but the directional decision failed even on the fit charts, and abstention failed on fresh backgrounds.

| Final actor | First action on all 288 fresh charts | Correct trade-worthy pairs | Correct skip pairs | Mean actual signal cash, base / stress (USDT per episode) |
|---|---|---:|---:|---:|
| Ordinary PPO, each seed | WAIT | 0/43 | 29/29 | 0 / 0 |
| Branch feedback 42 | SHORT | 0/43 | 0/29 | −8.89 / −15.40 |
| Branch feedback 43 | SHORT | 0/43 | 0/29 | −8.89 / −15.40 |
| Branch feedback 44 | LONG | 0/43 | 0/29 | −8.87 / −15.32 |
| Prior raw-close value predictor | Mixed | 43/43 | 28/29 | +25.07 / +21.11 |

The raw-close reference used the unchanged five-neighbour fit data and chose before PPO bank outcomes were scored. It passed all three banks and had negative null net. Its cash uses the fixed WAIT continuation. PPO cash comes from running the full native policy over the entire episode. Every policy above was evaluated with the same simulator economics; null net equaled signal net for each PPO policy because their first decisions were constant on these charts.

**Fit versus new inputs.** Each treatment actor chose WAIT on 108 of 256 fit charts and its preferred trade side on the other 148. On the fit bank the mean probability of entry was 97.8–98.2% when a trade paid and 43.7–44.2% when neither side paid. Across the nine seed-by-fresh-bank rows it was 95.3–96.9% versus 94.7–96.6%. The conditional probability of LONG differed by less than 0.01 percentage point between LONG-paying and SHORT-paying fit charts per seed. Fit-bank participation separated the two regimes, but a useful directional decision did not emerge even there. The activity separation also largely disappeared out of sample. This localizes two failures; it does not identify a unique internal cause.

**Method.** Both arms fit the same mixed bank with the same RecurrentPPO network, initialization, rewards, costs, ordinary on-policy sampling, learning settings and 32,768 transitions per seed. The extra actor loss asked it to predict the relative attractiveness of all three first actions from simulator net cash, holding the suffix fixed to WAIT. The simulator outcomes and their 10-USDT soft-target temperature were used during optimization only. The PPO actors saw the existing signed past-candle cue and full history; the raw-close reference uses inputs chosen for the known synthetic recipe. Equal fit data and the same target table do not mean equal inductive biases.

**Checks and decision.** Fit branch cash was regenerated and matched the previous table exactly. The first sampled native rollout and initialization matched within each pair. The added loss gradient was checked against autograd and applied only to valid first-decision rows. A saved readout verified six exact endpoints and intermediate model/scaler pairs, reconstructed both classes of mirrored first decisions, and checked the actual economic gates across 6,912 fresh PPO episodes. The frozen descriptive probe reproduced the saved fresh actions. These are internal checks. Reject this particular auxiliary loss and training budget as a reason to start a BTC run. The result does not prove that every PPO implementation fails or that BTC lacks a tradable pattern.

[Fixed plan](plan.md) · [Training and evaluation](run.py) · [Primary results](summary.json) · [Fit versus fresh probabilities](probabilities.json) · [Raw-close positive control](reference_result.json)
