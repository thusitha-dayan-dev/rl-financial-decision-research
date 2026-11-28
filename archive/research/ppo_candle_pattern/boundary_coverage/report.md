# Can training examples in the missing interval recover WAIT?

Relocating four of the nine double-weight fit groups into the empty interval between 2.4269% and 2.50% lowered mean entry probability on new charts in that interval for every seed. Every model still chose ENTER on both orders of all 36 new gap pairs. The criterion passed for zero of three seeds.

| Seed | Gap P(ENTER), original to redistributed | Correct gap WAIT /36 | All WAIT /108 | Profitable ENTER /108 |
|---|---:|---:|---:|---:|
| 42 | 66.95% to 63.95% | 0 to 0 | 54 to 57 | 108 to 108 |
| 43 | 67.91% to 64.71% | 0 to 0 | 51 to 55 | 108 to 108 |
| 44 | 67.53% to 64.22% | 0 to 0 | 55 to 57 | 108 to 108 |

The retained controls used the original double-weight fit inputs. Treatments started from the identical per-seed actor and Adam states at update 2,560 and received 1,280 full-batch GPU updates. The intervention moved 16 of 256 fit rows, preserving four-row groups, orders, economic class, soft targets, row weights and counts. Three evaluation banks each used 72 previously unseen mirrored amplitude pairs. No threshold or endpoint was selected from their results.

A saved-endpoint check also found zero correct WAIT decisions on the 16 relocated training rows for every seed. Across seeds, predicted entry probabilities on those rows ranged from 61.45% to 66.51%. The difficulty was visible on examples used to train the actors. Other sub-boundary amplitudes produced small gains in WAIT while every profitable pair retained ENTER. The stratified design deliberately concentrates on the boundary.

![Gap scores and profitable decisions](comparison.png)

**Decision.** Close this coverage redistribution under the tested training budget. It was insufficient to learn the missing WAIT decisions, including the new fit cases themselves. Additional examples or updates at other budgets remain untested. Retain the earlier weighting result at its original scope. Do not transfer this change to the BTC baseline. A future learning-design study should first justify how its treatment can fit both sides of a sharp boundary while preserving the profitable side.

Internal checks verified source and model identities, matched initial optimizer states, novelty and mirror ordering, fresh-bank labels, fixed weighting and row counts, the saved treatment optimizer endpoints and exact prediction reproduction after reload. Three new supervised fits, zero simulator or PPO steps. [Plan](plan.md) · [Evaluation results](results.json) · [Relocated fit cases](fit_check.json).
