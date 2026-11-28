# Dataset claims checked: legacy versus current TRAIN

2026-10-14. Read-only audit requested by the user for `data/processed/BTC_USDT_multi_tf_train.parquet`, compared with the active `data/processed/version4.11/BTC_USDT_multi_tf_train.parquet`. These are different files/calendars; do not attribute every old defect to current training.

| Measure | User-named legacy TRAIN | Current v4.11 Futures TRAIN |
|---|---:|---:|
| Rows | 215,540 | 132,938 |
| Start | 2017-09-13 00:00 | 2020-01-27 00:00 |
| End | 2023-11-11 18:15 | 2023-11-11 18:15 |
| Expected regular-grid rows | 216,074 | 132,938 |
| Missing exact 15m timestamps | 615 | 0 |
| Off-grid rows | 81 | 0 |
| Row-count deficit | 534 | 0 |
| Non-15m transitions | 31 | 0 |
| Daily ema_cross at +/-5 boundary | 56.2123% | 61.7431% |
| Daily dist_EMA_50 at +/-5 boundary | 0.8017% | 0.7944% |
| 4h ema_cross at +/-5 boundary | 25.0515% | 25.1140% |
| Prepared market features / daily subset | 60 / 15 | 60 / 15 |

## Interpretation of the four claims

**Clipping: verified and currently relevant.** Both raw stored daily EMA-cross values and current environment-prepared daily EMA-cross values have the above saturation fractions. Upstream rolling-standard-deviation scaling and clipping lose magnitude distinctions before policy running normalization. Current Futures data has 61.74% boundary occupancy, so the concern did not disappear with the dataset migration. This is a representation limitation, not a proof that it causes policy losses or that removing daily inputs will profit. Full-history descriptive percentages are not fitted scalers or new training inputs.

**615 missing slots: verified for the named legacy file, absent in current TRAIN.** There are 615 expected timestamps missing plus 81 timestamps off the exact grid, giving a 534 total row deficit. First/last off-grid timestamps are 2018-02-09 10:13:14.789 and 2018-02-10 06:13:14.789. Current TRAIN is a contiguous 132,938-row grid. The initial diagnostic deliberately stopped on unexpected off-grid data; a follow-up index-only read identified it and the statistic was corrected to count exact grid membership rather than assuming every row was on-grid. The failed attempt log is preserved. v4.6 already documented 81 off-grid legacy source timestamps; this is rediscovery/confirmation, not a newly introduced production defect. Never round timestamps or fabricate candles to hide it. Current environment treats non-15m transitions as session boundaries, which does not repair historical row-window indicators.

**Scale differences: stage matters.** Stored parquet columns include raw prices/volumes and execution-only funding; they are not all neural inputs. Applying the current environment's actual preprocessing to the authorized in-memory frames retains 60 market features, with nonzero standard-deviation ranges 0.005412..4.135406 (legacy) and 0.004697..4.118581 (current). These are BEFORE MarketVecNormalize. Root training uses per-market-channel running standardization and clipping at 5, while bounded account fields bypass it. Therefore those pre-normalizer ratios (~764x/~877x) do not establish the policy receives unnormalized inputs or that large-scale channels dominate learning. Saved model normalizers were not loaded or replayed in this audit. Later standardization cannot restore upstream clipped EMA magnitudes.

**AUC 0.578 versus 0.561: unverified.** The user does not have the original script/report. Scoped searches found no reproducible matched 4h 15m-only/all-timeframe AUC receipt; numeric substrings in other reports belong to unrelated measures. No AUC refit was invented or performed. Reproduction requires label definition (16 bars versus four clock hours across gaps), fit/score membership, chronological purge for overlapping labels, estimator, seeds and train-only scaling. AUC ranks binary labels and is not net profitability. A 0.017 difference without those details and uncertainty does not prove causation. Moreover 15m-only removes hourly and four-hour features as well as daily; it cannot isolate the daily effect.

## Next decision linked to the model

Proceed toward the already selected matched daily-on/daily-off PPO design, with the current 61.74% saturation recorded as directly relevant evidence. Keep all other timeframe inputs, reward, action/execution rules and architecture fixed. Do not add rescaling fixes to the daily-off arm, remove all HTFs, or rerun full training from the old unversioned dataset. Daily removal tests the net contribution of the daily family, not whether EMA clipping alone is the cause. If later evidence supports a normalization intervention, register it separately rather than combine interventions now.

No candidate code changes or training command are ready from this audit. Exact paired budget, seeds, normalization/masking position, initialization and chronological development gates remain protocol work. The risk-state candidate stays deferred.

## Access, integrity and limitations

The explicit user request names only legacy TRAIN. A scoped registry `research/v4108_legacy_train_audit_access.json` records that authorization and copies existing reserved records/calendar restrictions; the default registry is unchanged. require_access precedes every hash/read. Denial checks for reserved TEST, unversioned VAL and unknown paths passed. No protected data, model, fit, policy rollout, collector, order or network access occurred.

Successful audit reads two TRAIN payloads; one earlier legacy payload read stopped at the strict grid assertion, followed by one index-only diagnostic read. Both successful input hashes matched before/after inspection; current digest matches the saved dataset manifest. Reusing the actual environment constructor with an in-memory frame exercised preprocessing without stepping or resetting. Legacy synthetic funding mode was used solely to permit feature preparation without nonexistent funding-event fields; no legacy economic evaluation occurred.

The result is a coordinator-run descriptive audit, not an independent whole-pipeline or model-forward certification. Historical raw archives were not reconstructed. Existing dataset and training code bytes were unchanged. Hashes, exact measurements and commands are preserved in audit.py, results.json, audit.log and parent_integrity.json.
