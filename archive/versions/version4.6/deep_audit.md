# v4.6 second audit — before full training

Date: 2026-09-28

**Conclusion:** The previous fixes and passing smoke tests establish the tested reward/stop contracts, not complete simulator correctness or profitability. Additional reproducible defects remain. Correct the intrabar execution-cost chronology and data-gap handling before treating the next full training run as a reliable experiment. Evaluation and resume safeguards also need work. None of the newly found issues, by itself, has been demonstrated to explain all historical losses.

This turn added an audit runner and evidence only. Production source, configuration, datasets, normalizers and model weights were not changed; no full training was started.

## 1. Exit costs still use information from after the exit — confirmed, active

Locations: `trading_env.py:325–340`, `:421–422`.

The repeated-candle bug is fixed, but `_close_position()` calculates spread/slippage from `raw_close[current_step]` and `raw_atr[current_step]`. For a gap stop executed at that candle's **open**, its eventual close and full-candle ATR do not exist yet. For an intrabar stop they are likewise future information. The gap multiplier also uses the eventual ATR to decide whether the opening gap was large.

Counterexample: identical initial candle, identical long entry, identical next opening gap to 97. Only subsequent values in the exiting candle differ:

| Later candle information | Opening gap | Reported fill | Net PnL |
|---|---:|---:|---:|
| Close 97, ATR 1 | 97 | 96.747055 | -81.930702 |
| Close 98, ATR 1 | 97 | 96.744705 | -81.987099 |
| Later range changes ATR to 3 | 97 | 96.769798 | -81.385536 |

All exits are `gap_sl`. A fill at the same known opening event changes when only its future changes. This is a causality defect in the simulator's **cost calculation**, distinct from leaking a future feature into the policy. The example's dollar difference is small; its contribution to full-run losses has not been measured.

Correction: pass an explicit execution reference price and information timestamp into the spread/slippage calculation. Opening gaps and intrabar stops should use already completed-bar volatility and the known execution event price; close executions can use the completed current bar. Use a future-candle-perturbation invariant test for both long and short exits.

## 2. Missing-market periods are compressed into ordinary 15-minute steps — confirmed, active on training data

Locations: `trading_env.py:799–800`; `process_zips.py` and `merge_timeframes.py` preserve missing timestamps without an episode/session boundary policy.

The training split contains **31 intervals longer than 15 minutes**. The largest transition is:

```
2018-02-08 00:30:00 -> 2018-02-09 10:13:14.789000
Elapsed: 33.7208 hours
Environment advancement: 1 step
```

The policy can carry a position over this interval as though a single normal bar elapsed. Cooldowns, trailing age, funding cadence, reward discounting and assumed time-based risk metrics count rows rather than elapsed time. Missing intermediate market paths are unavailable for stop simulation.

There are also **81 off-grid base-timeframe timestamps** in training. These already occur in the supplied February 2018 ZIP archive, so this is **not evidence that the parquet conversion created them**. The archive was inspected locally; its external authenticity was not verified. Do not blindly round the timestamps or synthesize OHLC candles.

The current validation and test splits have no gaps over 15 minutes. The training gaps are a small fraction of the dataset; they cannot be asserted to explain pervasive poor performance.

Correction: identify contiguous valid sessions before sampling episodes, and define how an episode settles before a missing-data boundary. Alternatively, use explicit elapsed-time transitions with an appropriate execution model. Document the irregular source intervals and verify them before resampling. Never invent tradable price paths to fill outages.

## 3. The merge's stale-data tolerance is undone by forward fill — confirmed, active on a small training subset

Locations: `merge_timeframes.py:104`, `:109`.

`merge_asof(..., tolerance=...)` correctly produces missing HTF values when the latest completed candle is too old. The following `base_df.ffill().dropna()` fills those missing values from earlier rows anyway.

Synthetic reproduction: the last 1h candle closes at 01:00, the configured tolerance is 2h, but at 06:00 the merged output still contains that candle's signal. Its age is 5h.

On the actual training dataset, **36 rows** exceed the 1h 2-hour tolerance and **34 rows** exceed the 4h 8-hour tolerance. These counts can overlap and should not be added as distinct bad rows. Maximum source-candle ages are about 33.22h and 31.97h respectively. No such violations were found in validation or test.

Correction: preserve an explicit availability/age mask through merge cleanup; exclude or split invalid intervals, or expose a documented missing-data state. An unconditional fill after applying tolerance defeats the rule.

## 4. Evaluation can silently run a normalized model on raw inputs — confirmed, conditional

Locations: `trading_evaluator.py:97–102`; schema conversion at `trading_env.py:210–214`.

If a caller supplies a normalizer path that does not exist, `ProfessionalTradingEvaluator` only prints a warning and proceeds with an unnormalized environment. A controlled missing-path probe confirms this fallback. A policy trained with `norm_obs=True` can then produce meaningless actions without an exception.

Also, only observation dimensions are effectively checked. Swapping the `MACD_pct` and `RSI_14` column positions preserves the 76-element observation shape but changes what each network input means. There is no saved ordered-feature/schema identity to reject this. Current train/validation/test schemas **do match**; this is a future data/checkpoint compatibility hazard, not a mismatch observed in today's files.

Correction: fail when a requested normalization snapshot is missing; make intentionally unnormalized evaluation an explicit option. Save ordered feature names, environment version, key trading settings, and dataset identity with model/normalizer pairs, then validate them before evaluation or resume. Shape equality is insufficient.

## 5. Resume can overwrite a better saved model with a worse one — confirmed, conditional

Locations: `trading_evaluator.py:325–361`; checkpoint discovery at `:27`.

Every new `TradingEvalCallback` starts with `best_score=-inf`, without restoring the score in the existing `selection_metrics.json`. On resume, the next merely eligible policy can overwrite the previous best.

Controlled example using fake save hooks and an isolated audit directory:

| Callback instance | Return | Drawdown | Selection score |
|---|---:|---:|---:|
| Before resume | +10% | 5% | 2.0 |
| New callback after resume | +2% | 5% | 0.4 |

The second result overwrites the saved selection metadata despite being worse. No real model was overwritten in this probe.

Separately, `find_latest_paired_checkpoint()` chooses by filesystem modification time. A deliberately newer timestamp on a 100k placeholder causes it to be selected instead of a 200k placeholder. Copying/restoring older checkpoints can therefore move training backward.

Correction: restore previous selection state only when the run/configuration identity matches; isolate genuinely new runs. Choose the largest validated training step rather than modification time. These issues do not affect the currently configured fresh run with `RESUME_FROM_CHECKPOINT=False` and a new production output directory, but do affect later recovery.

## Smaller confirmed configuration problems

- `config.PARTIAL_FILL_PROB` is not passed by `train_trading_agent()`. Setting it to 0.7 still creates the default training factory with probability 0.0. The earlier fix made the factory honor an explicit argument; the top-level config wiring remains missing. Current config is 0.0, so there is no current numerical mismatch. Source: `train_agent.py:286` and its environment construction.
- PPO reward normalization hardcodes `gamma=0.999` independently of `config.GAMMA` (`train_agent.py:338`). They match today; changing the config alone introduces drift.
- Advertised TQC mode is incompatible with the current `Discrete(3)` action space. Installed TQC construction fails with `AssertionError: ... only supports ... Box ... but Discrete(3) was provided`. PPO is the active mode. Reject unsupported TQC before starting workers, or design a separate continuous-action environment rather than presenting it as interchangeable.

## Learning limitations measured, but not proven root causes

### Higher-timeframe trend magnitude is frequently saturated

The std-only trend scaling followed by clipping in `feature_engineering.py:240–244` retains sign but often discards magnitude:

| Input | Training values at +/-5 | Validation values at +/-5 |
|---|---:|---:|
| Base `ema_cross` | 0.26% | 0.21% |
| 1h `ema_cross` | 4.62% | 7.21% |
| 4h `ema_cross` | 25.05% | 19.56% |
| 1d `ema_cross` | **56.21%** | **70.91%** |

These are not completely dead features: direction and unsaturated values remain. Clipping is intentional, so changing it is a modeling experiment, not a demonstrated bug fix. Measure a robust bounded transform or scaling based on known training statistics with controlled validation; do not remove all clipping indiscriminately.

### The observed account state does not uniquely determine active risk levels

A controlled change of a live position's SL from 98.5 to 99.5 leaves the observation vector exactly unchanged. SL/TP distances, entry price and extrema are absent from the account vector. The LSTM may infer some of this from history, so this is partial observability rather than proof that the policy cannot learn. Providing causal normalized risk distances is a possible later experiment; it changes the feature contract and requires fresh training.

### Dropout perturbs the PPO ratio even without an optimizer update

The installed RecurrentPPO collects rollouts with `policy.set_training_mode(False)` and evaluates optimization batches in training mode. `custom_networks.py:20` uses dropout=0.2. Across 640 repeated likelihood comparisons on 64 sampled real-observation/recurrent states, unchanged-weight ratios range **0.9617–1.0500**, standard deviation **0.0113**. With dropout off, they match exactly. No sampled ratio exceeded the +/-0.15 clip threshold.

This demonstrates extra likelihood noise, not catastrophic PPO failure. The probe used the historical v4.5 model with current environment observations solely to inspect this mechanism; it is not a performance replay or a causal attribution of trading losses. Use a controlled no-dropout baseline later, after simulator contracts are settled.

The earlier effective-decision sparsity and entry-filtering concern still applies. More indicators, equal LONG/SHORT exposure, or a larger network are not established remedies.

## Checks that did not reveal a problem

- All three current splits have sorted, unique timestamps, valid positive OHLC, and no NaN/Inf values. No fully constant market feature was found.
- Ordered feature schemas match across train/validation/test: 60 market features, then 16 account features; the four expected time features are last in the market section.
- Prefix-invariance checks for 15m, 1h, 4h and 1d indicators passed: engineering an initial prefix yields exactly the same historical values as engineering the longer sample and trimming it. Tested up to 2,500 source bars per timeframe, with a 1,500-bar prefix; this is bounded evidence rather than proof for every historical row.
- The regenerated feature values and column order in those sample ranges exactly match the stored parquet features. There was no evidence of stale pipeline output in those samples.
- Existing full-validation reward reconciliation and prior regression results remain relevant: no production code was edited in this audit. This second audit did not rerun the 12 unchanged baselines or a full training job.
- Held-out test data was inspected only for structure/transform integrity, not policy returns or parameter selection.

## Practical order before spending another full training run

1. Correct execution-cost information timing and add future-perturbation tests.
2. Define contiguous-session/gap behavior and fix the stale-HTF fill path. Regenerate affected data only after the rule is decided, preserving the original inputs and recording split identity.
3. Add required normalizer/schema/run checks and robust checkpoint/selection recovery; wire the remaining config fields and fail early for unsupported TQC.
4. Repeat the targeted contract checks and bounded integration smoke against these final contracts.
5. Then run a fresh PPO baseline. Treat feature scaling, risk-state additions and dropout changes as separate experiments rather than mixing them with correctness fixes.

The largest remaining uncertainty is still whether available observations support profitable entry selection after realistic costs. A more accurate simulator is necessary to test that, but does not supply a market edge.

## Reproduce

```powershell
python tests/audit_v46_deep.py
```

Evidence: `deep_audit/evidence.json`, `deep_audit/run.log`. The evidence includes SHA-256 hashes of the audited production files. Fake checkpoint/selection artifacts are isolated under `deep_audit/`; they are not loadable production models.

Installed versions inspected: Stable-Baselines3 2.9.0, sb3-contrib 2.9.0, pandas 3.0.5, PyTorch 2.9.0+cu129, Gymnasium 1.3.0. No packages were changed.
