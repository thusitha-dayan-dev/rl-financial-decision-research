# BTC hourly comparison

7 November 2026. The user approved the hourly market comparison after the [daily readout](../ppo_calendar_history/final_readout.md). The controller verified the three daily controls and their saved evaluations before launching the first fit (seed 42). The sequence is 42, 43, 44 with six evaluations after each fit. [Current phase](run/status.json) and [protocol](README.md).

After completion compare each hourly policy with its matched daily control at base and stress costs. [Previous project documents](launch_baseline/mapping.json).

### Possible 15-minute candle comparison

On 7 November the user proposed replacing the hourly path with the four 15-minute candles inside each hour. Compare 672 hourly OHLCV bars with 2,688 quarter-hour bars covering the same 28 completed UTC days and ending at the same midnight. Keep the daily inputs, decision times, missing-history rule, seeds, PPO budget, costs and evaluation blocks matched. Match frontend capacity across arms and check memory feasibility before committing compute. The earlier [eight-hour study](../ppo_history_comparison/final_readout.md) supplied 32 recent observations and addressed a shorter lookback.

Review the final hourly evidence before promoting this candidate. Seed 42 improved and seed 43 worsened at both cost settings. Compare trades, drawdown and per-block net outcomes for all seeds before deciding whether finer timing has enough support to take priority over the planned ETH/SOL comparison. A benefit confined to one seed leaves the candidate deferred.
