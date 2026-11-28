# BTCUSDT RL research

**BTC hourly detail comparison complete, 8 November 2026.** Hourly candles reduced losses in all three blocks at both costs for seeds 42 and 44. Seed 43 lost more. The registered result is NO_CONSISTENT_IMPROVEMENT. [Final results and per-trade costs](research/ppo_hourly_detail/final_readout.md).

The completed [BTC hourly versus 15-minute comparison](research/ppo_quarter_hour_detail/comparison_readout.md) returned **NO_CONSISTENT_IMPROVEMENT**.

The [completed eight-hour comparison](research/ppo_history_comparison/final_readout.md) found NO_CONSISTENT_IMPROVEMENT. After the daily and optional same-window hourly history work, step 3 compares the fixed RecurrentPPO recipe on BTC, ETH and SOL perpetuals. The DQN comparison follows. [ETH/SOL comparison workspace](research/ppo_eth_sol/README.md). ETH and SOL development inputs are ready with matched dates, reconciled funding, and verified loaders; [data readiness](research/ppo_eth_sol/README.md#training-inputs-ready). The [matched BTC/ETH/SOL GPU runner and checks](research/ppo_eth_sol/README.md#matched-training-runner) are ready. The [explicit synthetic candle-order comparison](research/ppo_candle_pattern/README.md#explicit-order-cue) is complete. A signed causal cue in the calendar input yielded 0/24 correct mirror pairs for each seed at 64 updates, matching candle-only decisions. The [first eight PPO updates](research/ppo_candle_pattern/early_updates.md) had a correctly signed first-decision gradient in every seed and update. The matched policies expressed very little directional preference and increased WAIT by update eight. The [direct cue coefficient](research/ppo_candle_pattern/README.md#direct-cue-coefficient) subsequently learned the rewarding sign in every seed and strengthened directional probabilities. All three still selected WAIT in 96/96 first decisions, with zero trades and 0/24 correct mirror pairs. The [single-chart frozen-policy readout](research/ppo_candle_pattern/layer_probe_report.md) found 86.5–94.8% correct direction at the candle-only extractor and 59.4–63.0% at the actor vector on fresh synthetic backgrounds. Native decisions were all WAIT. The [recurrent tap and BTC check](research/ppo_candle_pattern/localization/report.md) found declines across both synthetic stages. On 615 later BTC reset starts, the hourly market models had no consistent extractor advantage over the actor for the tested economic target. The [stateful BTC diagnostic](research/ppo_candle_pattern/stateful_run/report.md) completed all 171 saved mandates. It found no consistent extractor advantage after costs on visited entry states. Zero seeds met the economic criterion for testing an LSTM bypass. The [archived episode-reward curves](research/reward_objective_review/plateau/report.md) associate the near-zero v4.0 reward with a nearly flat evaluation policy. v4.11 continued trading while its sampled reward hovered near −1.1. The current history runner has no saved training episode-reward curve. The [selected-entry loss split](research/ppo_candle_pattern/entry_loss_split/report.md) attributed 52.66% of bounded losing cash to entries where neither side paid, with the larger category varying across blocks. The [saved WAIT-filter test](research/ppo_candle_pattern/no_trade_readout/report.md) found that the primary actor readout saved only 24.47 USDT beyond matched random abstention in pooled selected decisions and did not consistently recognize no-trade states. The [entry ranking and concentration check](research/ppo_candle_pattern/entry_ranking/report.md) found negative net in all six actor top thirds and all three chronological cutoff checks. Use the completed BTC comparison when choosing the common history input for the cross-market plan.

[Latest bounded reopening assessment](research/post_gamma_priorities/reopening_assessment.md) Â· [Final checkpoint: established findings, limits and conditions to reopen](research/post_gamma_priorities/closure.md) Â· [Current status](research_status.md) Â· [Input evidence map](research/post_gamma_priorities/causal_input_map.md) Â· [Random benchmark](research/post_gamma_priorities/final_readout/report.md) Â· [Cost tables](research/post_gamma_priorities/cost_hurdle/tables.md)

| Established | Current finding |
|---|---|
| Performance | MIXED random benchmark; prior negative gates unchanged; no validated profitable candidate. |
| Costs | Realized fees + signed funding + recorded slippage: base 21.50â€“21.94, stress 34.18â€“35.72 entry-notional bps, excluding spread. |
| Inputs | Ratio columns exist in 1,166 ZIP headers; values/timing not validated. OI recipe-specific coverage rejection remains. |

| Not established | Limit |
|---|---|
| Alpha impossibility | Neither absence of all alpha nor impossibility of profitable BTC trading is proved. |
| Sole root cause | No single bug or complete friction/market-loss decomposition established. |
| New input value | Untested OI/ratio/premium questions are neither useful-alpha findings nor evidence of uselessness. |

| Conditions to reopen | Required basis |
|---|---|
| New question | Nonredundant economic mechanism, justified direction and one target/exit, compatible costs, decision-changing evidence. |
| Causal data | Point-in-time inputs and explicit missingness treatment; preserve prior gates. |
| Ratio premise | First verify selected fields' definitions, changes over time and publication timing; no unrestricted feature hunt. |

The research tables summarize earlier studies. [Prior news screen](research/news_signal_feasibility/event_support_report.md). [Preserved prior root documents](research/ppo_history_comparison/baseline/mapping.json).
