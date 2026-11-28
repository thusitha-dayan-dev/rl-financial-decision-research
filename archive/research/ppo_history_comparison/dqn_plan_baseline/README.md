# BTCUSDT RL research

**The matched PPO eight-hour comparison is in progress. Seed 42 control completed all 114 mandates. Its 32-lag counterpart has started training.**

Agreed order after the paired readout: test direct access to the preceding 28 completed daily candles with PPO, then consider Recurrent Double DQN.

[Current study and live state](research/ppo_history_comparison/progress.md).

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
