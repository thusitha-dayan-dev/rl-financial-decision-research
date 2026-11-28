# Frozen recurrent Double DQN settlement trace

Seed 44 entered every base-cost loss-only chart. Both frozen models received exactly that same LONG/SHORT commitment on the same eight pre-decision closes; seed 43's trade branch is counterfactual where it would choose WAIT. The control branch committed to WAIT from the beginning. Later steps have only one legal action, WAIT. All values are measured before receiving the final reward in 100 log equity-return units. Intermediate rewards are zero and gamma is one.

| Charts | Model | Mean Q at entry | First forced WAIT | Last forced WAIT | Realized trade reward | Last Q positive |
|---|---:|---:|---:|---:|---:|---:|
| Fit | 43 | -0.0937 | -0.0893 | -0.0907 | -0.0888 | 0/108 |
| Fit | 44 | +0.1106 | +0.0627 | +0.0281 | -0.0888 | 70/108 |
| Held forward | 43 | -0.0524 | -0.0584 | -0.0684 | -0.0888 | 10/172 |
| Held forward | 44 | +0.1279 | +0.0959 | +0.0662 | -0.0888 | 118/172 |

Seed 44 ranked its chosen entry above immediate abstention on all 108 fit and 172 held-forward rows. Mean fit abstention Q was +0.0264 at the decision (realized zero). Seed 43 ranked that same entry above abstention on zero fit rows and 24 held-forward rows. Rows are paired mirrors and future twins from 27 fit and 43 held-forward backgrounds. These are descriptive conditional statistics.

The seed 44 discrepancy persists at the last step, where training uses the observed reward directly. Mean overvaluation grows further when traced back to the entry. The final online network does not reveal the historical target-network predictions or optimizer trajectory. The observation neither diagnoses a reward bug nor establishes the cause of market losses. Keep the original three-seed failure. If pursuing this mechanism, compare last-step errors on weak and strong charts with the same committed direction and similar candle amplitude on opposite sides of the known profitability boundary, before considering another fit.

Verification used archived source/input/checkpoint hashes, causal decision-prefix parity, exact held-forward action parity and separate reconciliation of every selected terminal reward against the archived branch cash. This is an internal readout. [Metrics](metrics.json) · [Figure](trade_values.png) · [Reproduction code](../settlement_trace.py) · [Previous documents](predecessors/mapping.json).
