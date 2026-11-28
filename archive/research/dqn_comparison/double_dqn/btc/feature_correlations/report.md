# BTC training feature correlations

User-requested descriptive fit-data review.

Source research/dqn_comparison/data/btc_hourly/fit.parquet. SHA-256 728cd6ddc88ea7264e9008e7e0083c8555a629f661210a56b5733051cbfcb149.
45,581 rows from 2020-11-09 00:00:00 through 2022-02-26 19:00:00.
Stored columns 86. Native market columns 60.
Missing values 0, infinite values 0.
Constant stored columns ['1-d_hour_sin', '1-d_hour_cos']; constant market columns [].
Among 1770 unique market pairs, absolute Pearson thresholds 0.90 / 0.95 / 0.99 give 9 / 0 / 0 pairs.

| Feature | Feature | Pearson | Spearman | First third | Middle third | Last third |
|---|---|---:|---:|---:|---:|---:|
| 4-h_RSI_14 | 4-h_dist_EMA_50 | 0.9275 | 0.9414 | 0.9243 | 0.9355 | 0.9221 |
| 1-h_RSI_14 | 1-h_dist_EMA_50 | 0.9267 | 0.9387 | 0.9190 | 0.9258 | 0.9347 |
| 4-h_ema_cross | 1-d_dist_EMA_50 | 0.9151 | 0.9003 | 0.6463 | 0.9117 | 0.9002 |
| 1-d_RSI_14 | 1-d_dist_EMA_50 | 0.9106 | 0.9174 | 0.8886 | 0.8410 | 0.9083 |
| ema_cross | 4-h_RSI_14 | 0.9091 | 0.9299 | 0.9161 | 0.9106 | 0.8943 |
| MACD_pct | dist_EMA_50 | 0.9091 | 0.8829 | 0.9094 | 0.9166 | 0.9106 |
| 1-d_RSI_14 | 1-d_BB_pct | 0.9069 | 0.9222 | 0.8726 | 0.9085 | 0.9120 |
| ema_cross | 1-h_dist_EMA_50 | 0.9062 | 0.9076 | 0.9068 | 0.8972 | 0.9041 |
| ema_cross | 4-h_BB_pct | 0.9000 | 0.9412 | 0.8972 | 0.9048 | 0.8890 |
| RSI_14 | dist_EMA_50 | 0.8989 | 0.9300 | 0.8899 | 0.9008 | 0.9059 |
| 4-h_RSI_14 | 4-h_BB_pct | 0.8954 | 0.9136 | 0.9020 | 0.9116 | 0.8726 |
| 1-h_MACD_pct | 1-h_momentum_20 | 0.8936 | 0.8681 | 0.8966 | 0.8929 | 0.8912 |

The native frozen environment constructor supplied market features, including HTF log distances, column exclusions and final feature clipping. No environment steps or policy calls were needed. This matrix precedes MarketVecNormalize. Account observations, queued actions and the separately indexed 28-day hourly tensor are outside this matrix. Stored parquet column count and policy observation width have different meanings.

The thirds are contiguous portions of the fit data for descriptive stability checks. Correlations use equal weight per stored 15-minute row, including forward-filled higher-timeframe features. High correlations identify shared variation. They do not establish that removing a feature helps learning, explain market losses, or measure predictive profitability. Low pairwise correlation also leaves nonlinear dependence possible. Raw OHLC levels share price trends and should be interpreted with that limitation. Undefined constant-column correlations are excluded from heatmaps and listed in quality files.

Decision — retain these as descriptive diagnostics. Feature removal requires a separate learning comparison justified by more than correlation alone. No causal root-cause attribution follows from this result.

[Market Pearson](market_features_pearson.csv) · [Market Spearman](market_features_spearman.csv) · [Market pairs](market_features_pairs.csv) · [Stored Pearson](stored_columns_pearson.csv) · [Quality](market_features_quality.csv) · [Script](analyze.py).

Feature boundary occupancy in this fit partition

- 1-d_ema_cross has 56.61% of rows at absolute value 5.
- 4-h_ema_cross has 35.52% of rows at absolute value 5.
- 1-h_ema_cross has 6.51% of rows at absolute value 5.

This measures boundary occupancy after preprocessing. The earlier soft-EMA comparison ended NO_CONSISTENT_IMPROVEMENT on a different sample and recipe. [Earlier conclusion](../../../../../versions/version4.119_ema_memory_recovery/conclusion.md).
