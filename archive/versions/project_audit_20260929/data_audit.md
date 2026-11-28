# Independent data and feature audit, 2026-09-29

This audit finds **no new large ingestion error or active whole-dataset preprocessing leak that explains the negative v4.7 result**. It confirms substantial loss of trend magnitude, a different validation regime, and measurable historical gap effects. These are representation and generalization risks, not proof that a particular feature change will make the strategy profitable.

Scope: all training/validation observations, source raw bars through validation end 2025-03-06 21:00, and all relevant ZIP archives through March 2025. No held-out test performance, model inference, optimization, GPU work or production writes. The script sets numerical thread counts to one. The active dropout experiment is untouched.

Reproduce with `python tests/full_audit_data.py`; detailed evidence is [data_evidence.json](D:/Project/Final-ml/versions/project_audit_20260929/data_evidence.json), [data_rolling_windows.csv](D:/Project/Final-ml/versions/project_audit_20260929/data_rolling_windows.csv), and [data_gaps.csv](D:/Project/Final-ml/versions/project_audit_20260929/data_gaps.csv). Production source and dataset SHA-256 hashes are recorded. The script owns only diagnostic outputs.

## Ranked findings

| Priority | Finding | Confidence | Likely importance |
|---|---|---|---|
| 1 | Daily trend scaling discards magnitude across most validation observations | Confirmed numerically | Material representation limitation; no causal performance attribution |
| 2 | Validation is a persistently positive daily EMA regime with lower volatility than training | Confirmed numerically | Material distribution shift; must test robustness across time windows |
| 3 | Rolling features span historical gaps even though execution is split into sessions | Confirmed numerically | Limited training contamination; no direct validation gap effect |
| 4 | A few raw close-time fields are malformed, but no selected candle is early | Confirmed against supplied archives | Low-frequency archival issue; not a demonstrated validation-loss cause |

**1. Daily trend saturation loses economically distinct magnitudes.** `feature_engineering.py:237` divides `ema_cross` and `dist_EMA_50` by rolling standard deviation without mean subtraction, then clips to ±5 at `:244`. The 30-day daily normalization window is configured at `config.py:62`, whereas the underlying slow EMA spans 200 days. A persistent nonzero trend divided by a small short-window standard deviation saturates readily. Daily `ema_cross` is clipped on 56.21% of training and 70.91% of validation rows. Within the validation observations that all encode as +5, the raw EMA50/EMA200 gap ranges from **+3.60% to +32.58%** (10th–90th percentiles +11.50% to +30.50%). These distinctly different trend magnitudes become identical on that input; later VecNormalize cannot restore them. Four-hour clipping is 25.04%/19.56%. This is a concrete limitation, but the other inputs can retain correlated context.

The rolling mean subtraction also changes the semantics of retained momentum and MACD features (`feature_engineering.py:210`–`:228`). Daily normalized `MACD_pct` disagrees in sign with its raw value on 34.56% of training and 28.90% of validation rows; daily `momentum_20` does so on 25.46%/21.98%. These measure deviations from recent normal levels, not raw bullish/bearish signs. **Sign changes are not automatically a bug**: the network can learn a centered feature, and sign-preserving EMA features remain present. Historical changelog claims that a negative centered value necessarily makes the policy think the market is bearish go beyond the evidence.

**2. Validation differs materially from training.** All validation daily EMA50/EMA200 gaps are positive, versus 54.97% of training rows. Validation contains only **450 distinct completed daily candles**, versus 2,251 in training, even though those values are repeated across 43,187 and 215,477 15-minute observations. Those repeated values are not independent daily regime examples.

| Descriptive market measure | Training | Validation |
|---|---:|---:|
| Continuous 15m log-return standard deviation | 0.4380% | 0.2834% |
| Median raw ATR / close | 0.4177% | 0.3144% |
| Rows where ATR floor of 0.5% applies | 61.44% | 81.05% |
| Mean raw 15m Bollinger width | 2.1521% | 1.6104% |
| Daily raw EMA gap mean | 4.47% | 16.11% |
| Daily raw EMA gap positive | 54.97% | 100.00% |

The retained `BB_width` is itself rolling-standardized; many other absolute volatility columns are excluded (`config.py:95`–`:105`), and base ATR/OHLC leave the observation matrix (`trading_env.py:90`). Risk context is therefore mostly relative and indirect while execution depends on raw ATR with a fixed percentage floor. Higher-timeframe price geometry still provides some absolute percentage-scale information, and the recurrent policy can infer some missing context; it would be inaccurate to say that the model has no volatility information. A direct causal ATR/close and stop-distance representation is a justified isolated experiment, not an established repair.

**3. Session-safe execution does not make historical rolling windows session-local.** The environment treats irregular intervals as session boundaries (`trading_env.py:56`), but indicator code uses row-count windows and EWM across the raw sequence (`feature_engineering.py:27`, `:53`, `:220`). Within training, 18,487 rows (8.58%) use a 672-row base scaling window with nonstandard elapsed duration; its longest span is 1.201 times nominal. The corresponding 1h and 4h normalization effects cover 7.94% and 4.99% of training rows. Base 14-bar windows are affected on 342 rows (0.159%), but the worst spans 11.30 times nominal after the February 2018 outage. The raw 15m series' longest gap is 33.72 hours.

There are **zero affected normalization or 14/20-bar windows in validation**. These features remain causal; the issue is that a nominal bar-count lookback can represent more elapsed time, and deltas after outages absorb a multi-hour return. Resetting every EMA at gaps would also introduce warmup behavior, so any revision should predeclare how indicators restart and how warmup rows are handled.

**4. Raw close timestamps do not reveal an active early-candle leak.** The ingestion drops `close_time` (`process_zips.py:67`–`:74`) and the merge infers nominal availability (`merge_timeframes.py:76`, `:106`). The follow-up maps every anomalous source candle into the actual splits: **zero train and zero validation rows are earlier than the supplied raw close plus its timestamp quantum**. The only four nominally early cases are 1 ms discrepancies on 2017-09-06, before training starts. Other unusual closes touch 172 distinct training observations (0.0798%) and no validation observations. Three source bars on 2020-12-21 have impossible close-before-open metadata; one base row is selected. See [the close-time report](D:/Project/Final-ml/versions/project_audit_20260929/data_close_time_supplement.md) for counts and limits.

## Hypotheses ruled out in the audited data

**No raw ZIP→master corruption found.** The audit parses 458 ZIP files across five used timeframes, including the 2025 ms→us transition. It compares 788,533 5m, 262,850 15m, 66,082 1h, 16,535 4h and 2,758 daily source rows. After the production cleaning rules, all six retained numeric columns match the saved masters exactly; timestamps match too. No unreadable archives, mixed-unit files, missing required values, duplicate timestamps, conflicting duplicates, nonpositive prices or OHLC clamping triggers occur in this scope. The existing auto-unit heuristic (`process_zips.py:16`) is theoretically unsafe for mixed-unit files, but **zero files trigger that condition here**. Data collection started in September 2017 for 5m/15m and August for higher timeframes; the frozen common training interval starts September 13.

**The global fractional-time scaling branch is inactive.** `trading_env.py:172`–`:177` would compute full-frame means/stds for legacy `fractional_days/weeks` columns, but there are zero such columns in the active schema. The hourly raw-volume log branch at `:162` is also inactive because those columns are removed. Constructing each split's environment on its first 4,096 rows produces exactly the same first 4,096 market features as constructing it on the full split: maximum absolute difference **0.0**. This corroborates the previous feature-generation prefix checks without claiming safety for arbitrary legacy schemas.

**Excluded 5m features cause zero actual row losses.** The merge still requires 5m source availability even though every 5m input is subsequently dropped. That is an unnecessary dependency, but within the frozen train/validation intervals it removes **zero rows**. The 215,540 base training rows become 215,477 because of unavailable 1h/4h features: 36 and 34 misses, with overlaps, yield 63 distinct dropped rows. Validation loses zero rows. Removing the unused 5m join would simplify the pipeline, but cannot explain this run's result.

**Higher-timeframe prices are current-close log distances, not misaligned next returns.** `trading_env.py:138` converts all retained 1h/4h/1d OHLC prices into `log(base_close / completed_HTF_price)`. None reaches the fallback shift-return branch at `:141`. This is a causal reference-price representation, despite the surrounding comment mentioning base returns. Base OHLC is deliberately absent from the market features, so there is no direct base one-bar return input. That omission is a modeling choice, not a target offset defect. Existing full-data as-of checks matched retained source values exactly and bounded their ages.

## Historical interpretation and next experiment

The available changelogs document real historical problems: missing RSI and duplicated/scaled/dead inputs in v4.1; large feature removal in v4.3; sign-preserving trend changes, feature clipping and a larger embargo in v4.4; signed volume restoration in v4.6; bounded merge/session handling in v4.7. Current source and saved data confirm those active behaviors. They do not prove each historical feature change improved returns, because several settings and environment semantics changed together and the retained version files are not full immutable code snapshots.

Causal rolling indicators can legitimately use earlier training-period market history when computing later validation inputs. The fact that a lookback overlaps a prior split is not, by itself, future leakage. EMA200 and nested indicator lookbacks can extend beyond the nominal 30-day scaler window despite the config comment about embargo coverage. Separate outcome horizons and any learned fitting must respect split boundaries, but discarding additional history is not an evidence-based cure for this loss.

Keep the current comparison intact. A later predeclared representation experiment can separately test (a) non-saturating daily trend magnitude and (b) explicit ATR/price and active stop/target distances. Use fixed costs and held-out time windows; avoid interpreting raw feature sign or indicator count as demonstrated trading edge. The completed zero-friction result is already negative, so this audit does not support explaining the loss by fees alone.
