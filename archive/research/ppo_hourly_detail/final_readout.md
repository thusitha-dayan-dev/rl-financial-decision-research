# BTC hourly detail, final readout

8 November 2026. **NO_CONSISTENT_IMPROVEMENT** under the original all-seed rule. Seeds 42 and 44 improved at base and stress costs. Seed 43 deteriorated at both. Each cash row sums 57 accounts initialized separately at 10,000 USDT across three chronological development blocks. The 18 new streams and 18 retained daily streams all reached the full horizon, had sufficient trades and had negative net PnL.

|Seed|Cost|Daily net|Hourly net|Delta USDT|Trades daily / hourly|Worst DD % daily / hourly|Blocks above log margin|
|---:|---|---:|---:|---:|---:|---:|---:|
|42|Base|-4,030.75|-3,230.87|+799.88|768 / 649|3.44 / 2.98|3/3|
|42|Stress|-8,660.72|-5,464.64|+3,196.08|772 / 658|4.50 / 3.14|3/3|
|43|Base|-2,492.89|-4,503.99|-2,011.10|472 / 722|2.49 / 4.31|1/3|
|43|Stress|-4,248.06|-6,766.14|-2,518.08|474 / 727|2.89 / 3.36|1/3|
|44|Base|-5,562.32|-4,536.42|+1,025.90|794 / 765|4.22 / 4.23|3/3|
|44|Stress|-8,764.67|-7,135.51|+1,629.16|814 / 769|4.79 / 4.04|3/3|

|Seed|Cost|Arm|Net/trade USDT|Executed gross/trade USDT|Total fees|Total signed funding|Recorded slippage|
|---:|---|---|---:|---:|---:|---:|---:|
|42|Base|daily|-5.25|-3.03|1,707.13|-6.37|2,314.47|
|42|Base|daily_hourly|-4.98|-2.81|1,439.31|-32.54|1,941.72|
|42|Stress|daily|-11.22|-8.98|1,734.59|-9.52|4,810.03|
|42|Stress|daily_hourly|-8.30|-6.13|1,463.90|-32.89|3,980.73|
|43|Base|daily|-5.28|-3.10|1,049.88|-18.14|1,410.02|
|43|Base|daily_hourly|-6.24|-4.03|1,615.05|-20.90|2,212.82|
|43|Stress|daily|-8.96|-6.76|1,060.46|-18.32|2,876.02|
|43|Stress|daily_hourly|-9.31|-7.10|1,624.71|-17.21|4,456.80|
|44|Base|daily|-7.01|-4.78|1,775.62|-12.04|2,430.53|
|44|Base|daily_hourly|-5.93|-3.72|1,706.32|-13.29|2,320.05|
|44|Stress|daily|-10.77|-8.54|1,826.25|-12.82|5,045.55|
|44|Stress|daily_hourly|-9.28|-7.06|1,722.23|-16.16|4,735.44|

Executed gross per trade is (net + fees + signed funding) / trades. Slippage is already embedded in fill prices. For seed 44 at base costs, fees fell by about 69 USDT while net improved by 1,026. Its per-trade result also improved despite only 29 fewer trades. Seed 42 traded less and improved its per-trade result. Seed 43 traded more and lost more per trade. Entry timing, direction, size and subsequent price paths can all differ. These comparisons cannot isolate which mechanism caused the differences.

Primary saved verification matched six 1,048,576-step / 64-update fit receipts, model and normalizer hashes, matched initial weight digests and common reset schedule prefixes. All 684 mandate traces and ledgers reconciled with 36 stream summaries and the published decision. The verification reused the accounting code. Views are on previously consumed development periods. [Per-block records](run/result.json) and [fixed protocol](README.md).

Next decision: give the design of a matched 672-hour versus 2,688-quarter-hour BTC comparison priority before ETH/SOL. The second improving seed passes the planning condition in the project ledger, while seed 43 keeps the hourly gate failed. Match information cutoff, 28-day window, base/daily features, decision cadence, seeds, training budget and comparable capacity. Establish input/memory feasibility before allocating fits. If the new representation requires a different encoder or weight geometry, budget matched hourly controls as well. Keep the original current-only results as a descriptive check against recovering a weaker daily baseline.
