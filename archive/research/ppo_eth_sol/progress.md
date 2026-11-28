# Matched BTC, ETH and SOL study

9 November 2026, 11:09 Asia/Colombo. The user approved the nine-fit hourly study. The controller started the BTCUSDT seed 42 fit on CUDA. [Live status](matched_run/status.json) · [Registered cells](matched_run/plan.json) · [Original documents](launch_baseline/mapping.json).

Each market's loaded fitting frame had 45,581 rows and 86 columns in the same order. The 60 market features matched the BTC schema and the BTC and altcoin indicator code hashes matched. Each initial environment returned 86 observation values, including 60 market values, 22 account fields, three pending-action flags and one lookup key. The external fit calendar had 503 rows including warm-up and 13,580 values per row in all three markets. The hourly arm represents 672 distinct completed hourly candles over 28 days. Scalers are fitted separately on each policy's training observations.

10 November 2026. Completed nine fits and all 54 evaluations. Recomputing the registered readout reproduced the saved result exactly. All streams were net-negative. Neither ETH nor SOL consistently improved on BTC. Close this comparison and retain the checkpoints. The contribution of action-learning weaknesses to market losses remains open. [Market and seed results](final_readout/report.md). [Dates, data checks and limitations](README.md) · [Decision rule](protocol.md).

[Operational update](cooling_change/decision.md). The automatic cooling schedule has been withdrawn. SOL seed 42 retained its in-progress fit. Future matched workers use continuous execution.
