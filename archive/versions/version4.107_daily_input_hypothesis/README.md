# User hypothesis: daily inputs interfere with PPO learning

2026-10-14. This is a source/metadata and prior-work assessment, not a new training result. The user suspects merging daily information into the 15-minute observation prevents useful pattern learning. It is plausible and testable; neither causation nor a profitable repair is established.

## Verified now

The v4.11 dataset manifest lists 60 market features, including 15 daily fields. The Futures builder resamples 15-minute raw candles into complete higher-timeframe bars, shifts daily open indices by one day to completion, then uses backward as-of joins. Funding augmentation preserves the observation schema. The current training data lineage is v4.10 Futures to v4.11 funding; the legacy merge_timeframes.py is not the sole authority for this dataset.

Two existing synthetic tests freshly passed: incomplete higher-timeframe bars are excluded; higher-frame inputs become visible only after completion with suffix invariance. These are bounded implementation tests, not a fresh raw-data/entire-catalog audit or proof every daily boundary has been verified.

Most daily indicator values repeat between daily closes. A normal complete day contains 96 base 15-minute decisions, which do not constitute 96 independent daily observations. However, four daily OHLC inputs are converted by trading_env.py into log(current 15-minute close / completed daily reference price), so they can vary intraday; saying all daily input channels are constant would be wrong. Mixed timescales alone are not an error or proof that the recurrent network cannot learn.

feature_engineering.py still scales ema_cross and dist_EMA_50 by rolling standard deviation and clips to the configured bound. Historical 2026-09-29 audit documented substantial daily trend saturation on its older dataset. Its percentages must not be reported as freshly measured v4.11 Futures facts. Lost encoded magnitude is a representation concern; other features and recurrence may carry correlated information.

## What earlier work did not settle

v4.9 sensitivity replaced volume/all-market/account/time groups in an already fitted old policy; it did not freshly train paired daily-on/daily-off PPO policies. Such input zeroing can produce distribution shift and cannot by itself estimate the performance of a retrained model. v4.47 considered removing daily inputs but selected post-scaler bounding instead. Searched experiment/test/version records did not locate a completed matched PPO daily-feature removal comparison; this is a scoped search finding, not an exhaustive absence proof.

The failed v4.105 standalone daily reversal rule is unrelated to whether daily context helps the user's 15-minute PPO. Do not use that failure to decide this question.

## Next model-linked decision

Prioritize preparing a bounded DAILY-ON versus DAILY-OFF PPO comparison for this user hypothesis ahead of v4.106's risk-state candidate. Risk-state work is deferred, not completed or disproved. Do not stack risk-state additions, daily normalization changes, exit changes or larger layers into this comparison.

A valid design trains both arms from fresh matched initial conditions on the same calendar, action/reward/execution semantics, cost assumptions, seed schedule and fixed budget; evaluates chronological development net results, drawdown, turnover, cost/funding and stability. Preserve the original dataset and all rows. Do not regenerate more history or drop warmup rows only in one arm. Preserve account and time-feature routing. Decide explicitly whether to use same-width neutral daily slots after observation normalization or a smaller-input architecture; the latter also changes parameterization. Only a reviewed, pinned protocol can resolve this and authorize fits. Blindly deleting columns from an existing saved model/normalizer is not a valid test.

Improvement without positive robust net results means daily context may be detrimental under that recipe but the profitability objective remains unmet. No difference does not prove all daily representations are useful; degradation suggests information was removed. One successful seed does not establish a repair. No study gates, budget or new model run have yet been registered here.

## Ledger and boundaries

COMPLETE: current status/registry read, dataset lineage and 15/60 field inventory inspected, prior comparison scopes reconciled, two existing synthetic tests passed. Zero market payload/checkpoint reads, fits, code edits, collector actions or orders. Parent v4.106 hashes verified; exact root originals preserved before update.

PENDING: exact paired ablation design and readiness review; no runnable training command. This coordinator assessment is not independent implementation approval. Profitability remains empirical; consumed TRAIN/VAL development-only; TEST/September reserved.
