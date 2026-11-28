# Frozen actor decisions around the planted 2.5% boundary

All six saved actors switched from WAIT to ENTER before the planted boundary in both candle orders. Each of the 12 decision curves switched once on the grid, and all actors entered on every above-boundary input. Changing the target moved each crossing closer to 2.5%. The low crossings for best-trade seeds 43 and 44 persisted when candle order was reversed.

The table gives the midpoint between the last WAIT and first ENTER input. The adjacent tested amplitudes are 0.005 percentage points on either side of the listed value. Order disagreement counts matched amplitudes at which swapping the two excursions changed the action. Both-enter-early counts below-boundary amplitudes where both orders entered.

| Target | Seed | Down then up | Up then down | Order disagreement / 140 | Both enter early / 70 |
|---|---:|---:|---:|---:|---:|
| Original summed | 42 | 2.05% | 1.88% | 17 | 45 |
| Original summed | 43 | 2.03% | 2.07% | 4 | 43 |
| Original summed | 44 | 2.02% | 2.06% | 4 | 44 |
| Best trade vs WAIT | 42 | 2.15% | 2.05% | 10 | 35 |
| Best trade vs WAIT | 43 | 2.21% | 2.22% | 1 | 28 |
| Best trade vs WAIT | 44 | 2.20% | 2.22% | 2 | 28 |

At 2.395%, still in the WAIT regime, best-trade seed 43 assigned entry probabilities of 0.674 and 0.681. At 2.505%, just inside the ENTER regime, these rose to 0.756 and 0.766. Seed 42 was more sensitive to order. For seeds 43 and 44, on most erroneous amplitude pairs both orderings already crossed the 0.50 decision threshold.

![Frozen gate curves for original and best-trade targets](boundaries.png)

**What was measured.** We generated 280 distinct paired eight-close inputs covering 1.805–3.195% in 0.01-percentage-point steps. The two orders reproduce the fixture's opposite price excursions at offsets −8 and −6. The actor uses exactly these relative closes. Evaluation used all six update-2,560 checkpoints with frozen weights and zero training updates. There were no environment steps. All new inputs were distinct from the fit and evaluation inputs at actor precision. Restored actors exactly reproduced all four saved banks' probabilities. Internal verification reconciled the paired decisions from the saved arrays.

**Interpretation and next decision.** This resolves where the binary participation error occurs on the specified family of synthetic inputs. Grid frequencies describe the designed sweep. Direction choice, cash returns, and BTC outcomes have separate tests. The fit bank's largest no-edge group amplitude was 2.427%, and the smallest profitable one was 2.509%. Nine no-edge groups had amplitudes between 2.22% and 2.5%. The models therefore entered early even in a region represented by losing fit examples. The next focused question is whether the existing training loss on those cases still pushes the actor toward WAIT and how that update competes with the other fit examples at these particular endpoints. Use these saved endpoints and their respective targets before considering a change to PPO or the reward.
