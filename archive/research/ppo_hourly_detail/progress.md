# BTC hourly comparison

7 November 2026. The user approved the hourly market comparison after the [daily readout](../ppo_calendar_history/final_readout.md). The controller verified the three daily controls and their saved evaluations before launching the first fit (seed 42). The sequence is 42, 43, 44 with six evaluations after each fit. [Current phase](run/status.json) and [protocol](README.md).

Completed 8 November. Six paired policies and 36 streams verified from saved records. Seeds 42 and 44 improved across all three blocks at both costs. Seed 43 deteriorated in aggregate. Registered result NO_CONSISTENT_IMPROVEMENT. The next task is the scoped design and feasibility check for 15-minute detail. [Readout](final_readout.md) and [previous documents](final_readout_baseline/mapping.json).

### Possible 15-minute candle comparison

On 7 November the user proposed replacing the hourly path with the four 15-minute candles inside each hour. Compare 672 hourly OHLCV bars with 2,688 quarter-hour bars covering the same 28 completed UTC days and ending at the same midnight. Keep the daily inputs, decision times, missing-history rule, seeds, PPO budget, costs and evaluation blocks matched. Match frontend capacity across arms and check memory feasibility before committing compute. The earlier [eight-hour study](../ppo_history_comparison/final_readout.md) supplied 32 recent observations and addressed a shorter lookback.

Review the final hourly evidence before promoting this candidate. Seed 42 improved and seed 43 worsened at both cost settings. Compare trades, drawdown and per-block net outcomes for all seeds before deciding whether finer timing has enough support to take priority over the planned ETH/SOL comparison. A benefit confined to one seed leaves the candidate deferred.

8 November decision: prepare matched fresh hourly and 15-minute arms with strict decision-to-fill ordering. [Design and feasibility](../ppo_quarter_hour_detail/README.md).
