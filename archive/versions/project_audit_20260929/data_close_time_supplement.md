# Raw close-time follow-up

No selected training or validation observation uses a candle before its recorded raw close time. Under the stricter convention of inclusive `close_time` plus one source timestamp tick, the result is also **0 training rows and 0 validation rows**. The full result is in [data_close_time_supplement.json](D:/Project/Final-ml/versions/project_audit_20260929/data_close_time_supplement.json:1563).

`process_zips.py:67` and `:74` discard `close_time`; `merge_timeframes.py:76` and `:106` reconstruct availability as open timestamp plus nominal timeframe. The audit reread the raw timestamp fields, respected the per-file ms/us units, and mapped every split row to the actual source candle chosen by that merge. This checks the supplied metadata, not exchange publication latency.

The only nominally early timestamps are four candles ending on **2017-09-06 16:00:00**: 5m, 15m, 1h and 4h. Their raw inclusive close equals nominal availability, giving a one-millisecond discrepancy under the stricter convention. All four precede the frozen training start, **2017-09-13**, and none is selected by any train/validation merged row. Daily bars have no close-time anomalies.

| Source timeframe | Irregular raw close timestamps | Train rows selecting those source candles | Validation rows selecting them | Selected rows before recorded availability |
|---|---:|---:|---:|---:|
| 5m | 17 | 15 | 0 | 0 |
| 15m | 16 | 15 | 0 | 0 |
| 1h | 15 | 19 | 0 | 0 |
| 4h | 19 | 146 | 0 | 0 |
| 1d | 0 | 0 | 0 | 0 |

These overlap across timeframes: **172 distinct training rows (0.0798%)**, zero validation rows, select at least one anomalous source candle. All included discrepancies delay nominal availability relative to the recorded raw close. The 5m features are excluded from the model. These counts describe direct source selection; earlier anomalous candles may also contribute to subsequent causal rolling indicators.

There is an archival metadata defect on **2020-12-21**: 5m at 14:05, 15m at 14:00, and 1h at 14:00 all claim `close_time=13:47:20.521`, before their own open timestamp. The 5m and 15m bars are each selected once, at merged timestamp 14:15; the malformed 1h candle is never selected. Such metadata should be quarantined or reconciled against the source when rebuilding. It is not an observed future-data leak, and its rarity does not support attributing the current validation loss to it. Importantly, using `close_time` blindly as the merge key would make this malformed metadata dangerous.

Reproduce only this follow-up with `python tests/full_audit_data.py --close-times-only`. The selection logic is [tests/full_audit_data.py:119](D:/Project/Final-ml/tests/full_audit_data.py:119); raw close-time unit handling is at [tests/full_audit_data.py:83](D:/Project/Final-ml/tests/full_audit_data.py:83). The command reads the recorded ingestion evidence plus source and train/validation indexes, and writes only the supplementary JSON. No models, production code, processed data or active training files were changed.
