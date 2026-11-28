# BTCUSDT RL research

**28-day PPO daily candle study launched on GPU, 5 November 2026.**

Six fresh paired fits compare current-only observations against current plus 28 completed UTC daily OHLCV candles. [Protocol](research/ppo_calendar_history/protocol.md) · [Study ledger](research/ppo_calendar_history/README.md) · [Live state](research/ppo_calendar_history/run_daily/status.json).

The [672-hour detail runner](research/ppo_hourly_detail/README.md) is prepared and tested on synthetic data. The next BTC decision follows the daily readout.

The [completed eight-hour comparison](research/ppo_history_comparison/final_readout.md) found NO_CONSISTENT_IMPROVEMENT. After the daily and optional same-window hourly history work, step 3 compares the fixed RecurrentPPO recipe on BTC, ETH and SOL perpetuals. The DQN comparison follows. [Market comparison plan](research/ppo_calendar_history/README.md#step-3).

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
