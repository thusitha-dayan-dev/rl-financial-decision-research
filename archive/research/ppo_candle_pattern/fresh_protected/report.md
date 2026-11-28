# Protected direction on fresh episodes and applicability to BTC

All three protected actors passed the registered hierarchical first-request criteria in all three fresh banks. Each got all 35 profitable groups and 37 WAIT groups correct across the three banks. The profitable/WAIT group counts by bank were 15/9, 13/11 and 7/17. Each group requires both candle orders and both null-future twins to be correct. There were 72 independent generator backgrounds and 288 chart rows per seed. All seeds used the same charts.

| Seed | Correct profitable groups, control → protected | Correct WAIT groups, both | Signal mean net, base (USDT) | Signal mean net, stress (USDT) |
|---|---:|---:|---:|---:|
| 42 | 0/35 → 35/35 | 37/37 | −4.32 → +20.57 | −7.49 → +17.42 |
| 43 | 35/35 → 35/35 | 37/37 | +20.57 → +20.57 | +17.42 → +17.42 |
| 44 | 35/35 → 35/35 | 37/37 | +20.57 → +20.57 | +17.42 → +17.42 |

These are means over all independent 10,000-USDT mandates including WAIT. All three protected actors averaged −4.32 base and −7.47 stress on identical causal inputs with balanced uninformative futures. Mean signed conditional-side margins increased for all seeds. Hierarchical cutoffs were fixed at 0.66720448, 0.67501507 and 0.67130633 respectively. Under the separate three-action categorical argmax, protected base/stress means were 20.01/16.46, 19.71/15.93 and 19.95/16.35. The registered success applies to the hierarchical rule and deterministic first request, followed by two WAIT requests.

The result confirms transfer of direction preservation to new draws of the same engineered pattern. It supplies 3,456 branch episodes, 10,368 checked environment transitions, zero new fits. Choices for every bank were saved before branch evaluation. Inputs differed from the compared fit and earlier evaluation rows, with exact parity for reference checkpoint outputs. Saved rewards and final equity were reconciled to the full ledgers. These are internal verification checks. [Plan](plan.md) · [Frozen registration](output/registration.json) · [Completion](output/completion.json) · [All results](results.json).

## BTC evidence

The matched hourly BTC baseline fits a standard MlpLstmPolicy via RecurrentPPO.learn. Its observer calls the parent train method. Adam weight decay is present, but BTC uses a single categorical head over WAIT/LONG/SHORT. For the learned distribution the conditional direction contrast is logit_LONG minus logit_SHORT. Both scores participate in the categorical PPO loss, unlike the isolated side row omitted from the synthetic participation BCE. The inspected BTC training path has no subsequent participation-only continuation. Every final model archive matched its fit receipt, contained a 3 × 128 action weight matrix, and followed a 1,048,576-step fit. [Baseline fit](../../../baseline_model.py) · [Training implementation](../../reward_alignment_execution/runner.py).

| Seed | Base development LONG / SHORT trades | Sum of LONG / SHORT trade net (USDT) | Conditional LONG probability, min / median / max on eligible named-pattern events |
|---|---:|---:|---:|
| 42 | 216 / 249 | −1,228.83 / −1,561.83 | 0.150 / 0.497 / 0.871 |
| 43 | 362 / 376 | −1,402.41 / −2,184.14 | 0.194 / 0.500 / 0.819 |
| 44 | 158 / 368 | −794.35 / −2,121.48 | 0.180 / 0.451 / 0.802 |

Counts and net are sums over 57 separate completed mandates per seed in the three consumed development blocks. This is an accounting split by executed side, not a compounded account or the causal effect of picking a side. Conditional LONG probability is P(LONG)/(P(LONG)+P(SHORT)), from the earlier stateful BTC range-reentry diagnostic, computed only on its eligible events. These data establish actual execution of both sides and variation in relative side scores. They do not establish effective directional forecasting. That named candidate's 810 later events had negative mean prescribed-side net in every block at both cost levels. [BTC pattern evidence](../../btc_range_reentry/report.md).

**Decision.** The particular omitted-gradient direction row in synthetic adaptation does not exist in the inspected BTC recipe. A broader weakening of a useful BTC signal during standard PPO and the percentage of market losses it could explain remain unidentified. No matched BTC counterfactual or repeatable profitable BTC reference has been established by these checks. Applying a synthetic cutoff or freezing one of BTC's categorical action rows would change a different quantity. Close this synthetic confirmation and retain the BTC baseline pending distinct market evidence. [Numerical BTC audit and ledger identities](results.json) · [Saved readout](readout.py).
