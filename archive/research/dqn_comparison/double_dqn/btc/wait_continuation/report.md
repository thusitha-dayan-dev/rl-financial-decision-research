# One-bar WAIT with native BTC policy continuation

Close this one-request WAIT rule. It failed the required consistency across seeds, periods and costs.

Opportunities 182/228; positive cash 89; negative 93; zero 0.
Same-side opening one bar later 152; no subsequent opening 0.
Flagged 67; passed cells 4/12; positive flagged-path net cells 0/12.

Each money column uses all 38 separately reset mandates per seed/cost across the two later blocks. Matched random is the expected equity change from deferring equally many sampled entries per seed/block/cost. Only one original request per selected mandate was eligible for intervention.

| Seed | Costs | Sampled | Low-margin flags | Mean change | Random mean change | Mean final net with flags |
|---|---|---:|---:|---:|---:|---:|
| 42 | Base | 38 | 12 | -0.13 | -1.51 | -111.49 |
| 42 | Stress | 38 | 11 | +1.79 | +0.30 | -166.25 |
| 43 | Base | 23 | 9 | +1.39 | +0.21 | -31.69 |
| 43 | Stress | 23 | 8 | +3.60 | +0.49 | -55.21 |
| 44 | Base | 30 | 13 | +1.98 | +0.38 | -50.18 |
| 44 | Stress | 30 | 14 | +1.02 | -0.81 | -81.58 |

All selected native paths matched saved greedy choices, equity, rewards, funding and trade ledgers. The two branches share market history and the entire pre-decision account, queue and LSTM prefix. The alternative branches from exactly one request, retains native accounting and follows its own subsequent greedy actions to the original horizon. Both cash and discounted comparisons were computed. The restriction to original fills and late requests is retrospective; this is not evidence for a deployable repeated-entry filter. The sample shares development periods and has few independent mandates per cell. No threshold changes, raw price forecasts or model updates.

[Fixed plan](plan.md) · [Cell results](cells.csv) · [Code](run.py) · [Figure](cash_change.png).
