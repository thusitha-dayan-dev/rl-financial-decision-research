# BTCUSDT RL research

**BTC hourly detail comparison complete, 8 November 2026.** Hourly candles reduced losses in all three blocks at both costs for seeds 42 and 44. Seed 43 lost more. The registered result is NO_CONSISTENT_IMPROVEMENT. [Final results and per-trade costs](research/ppo_hourly_detail/final_readout.md).

The BTC hourly versus 15-minute comparison restarted on 8 November at 09:38 Asia/Colombo after a power interruption. The user approved one replacement hourly seed 42 fit. The six final fits and 36 evaluations keep the original design. [Progress](research/ppo_quarter_hour_detail/progress.md) and [live state](research/ppo_quarter_hour_detail/run/status.json).

The [completed eight-hour comparison](research/ppo_history_comparison/final_readout.md) found NO_CONSISTENT_IMPROVEMENT. After the daily and optional same-window hourly history work, step 3 compares the fixed RecurrentPPO recipe on BTC, ETH and SOL perpetuals. The DQN comparison follows. [ETH/SOL comparison workspace](research/ppo_eth_sol/README.md). ETH and SOL development inputs are ready with matched dates, reconciled funding, and verified loaders; [data readiness](research/ppo_eth_sol/README.md#training-inputs-ready). The [matched BTC/ETH/SOL GPU runner and checks](research/ppo_eth_sol/README.md#matched-training-runner) are ready. The [explicit synthetic candle-order comparison](research/ppo_candle_pattern/README.md#explicit-order-cue) is complete. A signed causal cue in the calendar input yielded 0/24 correct mirror pairs for each seed at 64 updates, matching candle-only decisions. The [first eight PPO updates](research/ppo_candle_pattern/early_updates.md) had a correctly signed first-decision gradient in every seed and update. The matched policies expressed very little directional preference and increased WAIT by update eight. The [direct cue coefficient](research/ppo_candle_pattern/README.md#direct-cue-coefficient) subsequently learned the rewarding sign in every seed and strengthened directional probabilities. All three still selected WAIT in 96/96 first decisions, with zero trades and 0/24 correct mirror pairs. The [single-chart frozen-policy readout](research/ppo_candle_pattern/layer_probe_report.md) found 86.5–94.8% correct direction at the candle-only extractor and 59.4–63.0% at the actor vector on fresh synthetic backgrounds. Native decisions were all WAIT. The [recurrent tap and BTC check](research/ppo_candle_pattern/localization/report.md) found declines across both synthetic stages. On 615 later BTC reset starts, the hourly market models had no consistent extractor advantage over the actor for the tested economic target. Finish the BTC history comparison before selecting further market training.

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
