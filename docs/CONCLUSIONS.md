# Conclusions and remaining uncertainty

Evidence cutoff: **17 November 2026**. Public documentation release: **28 November 2026**. Publishing this package did not rerun a market study or change a failed gate.

## Main finding

The completed studies do not establish a profitable Binance BTCUSDT futures strategy. The project produced a research implementation and a detailed body of evidence about specific learning recipes, execution assumptions and failed economic hypotheses. There is no single confirmed remaining code fix that guarantees profitability.

## Market learning results

The [BTC recurrent Double DQN study](../archive/research/dqn_comparison/double_dqn/btc/progress.md) completed three 1,000,000-transition fits and 18 deterministic streams. All streams had negative realized net cash. The registered classification remains `NO_CONSISTENT_IMPROVEMENT`.

| Seed | PPO base | DQN base | PPO stress | DQN stress |
|---|---:|---:|---:|---:|
| 42 | -48.96 | -95.03 | -89.12 | -162.31 |
| 43 | -62.92 | -29.19 | -126.33 | -51.39 |
| 44 | -51.16 | -55.80 | -100.53 | -83.30 |

Units: mean net USDT per separately reset mandate, aggregated over three later development blocks. DQN improved some relative comparisons, but that did not satisfy the all-seed fixed criterion or establish positive absolute economics. PPO and DQN had different training budgets and learning mechanisms.

The [BTC/ETH/SOL PPO study](../archive/research/ppo_eth_sol/final_readout/report.md) completed nine fits and 54 streams. Every stream lost. BTC had the smallest average loss in each seed at both cost settings; this does not make BTC profitable. Executed gross was negative before explicit fees and funding, so the losses cannot all be reduced to fees alone.

Separate [daily](../archive/research/ppo_calendar_history/final_readout.md), [hourly](../archive/research/ppo_hourly_detail/final_readout.md) and [quarter-hour](../archive/research/ppo_quarter_hour_detail/comparison_readout.md) history comparisons each failed their consistency criterion. A better seed or individual block did not become a passed study after the results were seen.

## Diagnostics narrowed hypotheses without finding an executable edge

- Q-margin filtering left negative remaining cash in every later seed/block/cost combination; high-margin trade mean was negative in 11/12 cells.
- One-bar WAIT continuation passed 4/12 later cells, all in block 2; final net remained negative in all 12.
- Whole-trade peer agreement failed all 12 fixed screens despite beating a matched random reference in 8/12.
- Feature/sign rules for direction and WAIT each passed 0/12 economic screens. Some exploratory associations remained, but were not promoted into signals.
- The joint 60-feature Ridge cash predictor passed 1/12 later cells; all six stress cells lost. It was closed without post-result alpha or threshold sweeps.

These outcomes and their scopes are recorded in the [BTC completed-work ledger](../archive/research/dqn_comparison/double_dqn/btc/progress.md). They use consumed development evidence and often overlapping opportunities. They do not prove that every nonlinear or history-based alternative must fail.

## What the eligible-WAIT diagnostic added

Earlier screens focused on entries. The [eligible-WAIT diagnostic](../archive/research/dqn_comparison/double_dqn/btc/eligible_wait_execution/report.md) explicitly examined previously omitted eligible WAIT states. All 342 original mandate paths passed native parity checks before branch outcomes were evaluated. It examined 8,197 sampled WAIT memberships and 2,547 original entries; weighted WAIT samples represented 132,412 eligible memberships.

Only one of 18 WAIT cells had a positive constant-side mean. Both directions lost on average in all nine stress cells. Hindsight positive branches existed, but no observable sequential candidate was selected. Membership counts are dependent path/seed/cost memberships, not independent market events. Stress paths also have different original states, so they are not a pure matched-cost intervention.

Internal native-path, source-identity and saved-arithmetic verification passed. **Independent review remains pending before promotion.** The separate joint-cash screen also has pending independent review. Completed scoped reviews elsewhere are not relabeled as pending merely because they excluded other questions.

## Synthetic learning is a separate result

The recurrent DQN synthetic study learned all 29/29 profitable-direction groups in each seed, but only seed 43 passed the full WAIT/economic criteria. The three-seed gate failed. Frozen traces showed seed 44 overvaluing losing actions, including seen fit inputs and points far from the decision boundary; the training-time cause remains unresolved. [Synthetic ledger](../archive/research/dqn_comparison/progress.md).

A separate protected PPO confirmation got 35/35 profitable and 37/37 WAIT groups correct for every seed on fresh generated episodes. The specific adaptation defect studied there was absent from the BTC recipe. This is useful synthetic evidence, not an explanation of all BTC losses or proof of market alpha. [Original report](../archive/research/ppo_candle_pattern/fresh_protected/report.md).

## Final research decision

The options-expiry candidate reached a bounded source-feasibility stage on 17 November. Six primary-document requests failed to establish the required complete methods, causal exposure construction and cost treatment. The outcome was `SOURCE_NOT_ESTABLISHED`. Zero market-data requests, fits, replays or collector restarts occurred in that prerequisite study. This is a source-readiness failure, not evidence that an expiry strategy loses money. [Report](../archive/research/options_expiry_feasibility/report.md).

Keep this route stopped until an accessible primary manuscript and reproducible signal definition are available. No new execution-ready strategy is selected. A future market study needs a distinct causal economic premise, a frozen protocol and the existing access/readiness checks. Further generic optimizer, reward or feature tuning is not justified merely by the desire to turn a negative result positive.

## Reading the comparison chart

[`scripts/plot_results.py`](../scripts/plot_results.py) reads the [saved BTC aggregate result](../archive/research/dqn_comparison/double_dqn/btc/run/result.json), groups each algorithm by seed and cost, and divides the summed three-block net by 57 separately capitalized mandates (19 per stream). It writes the chart and a derived CSV. No market payload or model is loaded.

There are no confidence intervals: the chart is descriptive and the cells share development periods. Zero denotes the cash HOLD reference in the original simulation. The chart should not be read as a compounded equity curve, a claim of independent samples, or a confidence statement about future profitability.
