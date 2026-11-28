# BTC 28-day daily candle comparison

7 November 2026. All six fits reached 1,048,576 steps and 64 PPO updates. All 36 deterministic development streams met their trade and horizon requirements. The registered decision is **NO_CONSISTENT_IMPROVEMENT**.

Each row pools 57 separately initialized 10,000 USDT mandates. Delta is daily minus current. DD is the largest drawdown within any mandate. The block count uses the registered 0.0001 paired log-growth margin.

|Seed|Cost|Current net USDT|Daily net USDT|Delta USDT|Trades current / daily|Worst DD % current / daily|Blocks above margin|
|---:|---|---:|---:|---:|---:|---:|---:|
|42|Base|-3,758.32|-4,030.75|-272.44|789 / 768|3.96 / 3.44|2/3|
|42|Stress|-7,361.82|-8,660.72|-1,298.89|807 / 772|3.73 / 4.50|1/3|
|43|Base|-3,570.21|-2,492.89|+1,077.32|568 / 472|2.59 / 2.49|2/3|
|43|Stress|-5,562.94|-4,248.06|+1,314.88|572 / 474|3.28 / 2.89|2/3|
|44|Base|-4,375.63|-5,562.32|-1,186.69|791 / 794|4.58 / 4.22|0/3|
|44|Stress|-8,083.16|-8,764.67|-681.52|807 / 814|4.95 / 4.79|0/3|

Seed 43 alone passed both relative cost comparisons, with fewer trades and smaller worst drawdowns. Seed 42 improved on two base blocks but the third outweighed those gains. For seed 44, zero blocks cleared the margin at either cost. All 36 stream net values were negative. The design measures relative benefit at this endpoint on reused development periods. The variation also leaves the effect of trading activity on PnL intertwined with entry selection.

Primary saved verification reconciled all 684 mandate traces and ledgers, 36 stream summaries, six model/normalizer pairs, source hashes, paired initial weight digests and common reset schedule prefixes. The original classification was reproduced from saved evidence. Verification used the shared accounting code. [Full block results](run_daily/result.json) · [Criteria](protocol.md).

Keep current-only as the BTC baseline. The proposed next bounded comparison tests whether hourly price and volume paths add value beyond the daily totals over precisely the same completed days. Its three daily control models can be reused and its three new fits await the launch decision. [Hourly study](../ppo_hourly_detail/README.md).
