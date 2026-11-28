# Version 4.5 Changelog - Runtime Contract Fixes

**Date:** 2026-09-22

## Scope

Version 4.5 fixes confirmed runtime bugs found during the v4.4 deep audit. It does not change the trading objective or add speculative strategy changes.

## Fix 1: Time-feature contract drift

**Problem:** v4.4 data contains four trailing time features (`hour_sin`, `hour_cos`, `dow_sin`, `dow_cos`), while the extractor hard-coded six. The final two non-time market features were therefore sent through Time2Vec.

**Fix:**

- Added `n_time_features` to `CryptoSotaFeatureExtractor`.
- Passed `config.N_TIME_FEATURES` from both PPO and TQC policy construction.
- Kept the environment fallback at four time columns.
- Added constructor validation for an invalid time-feature count.

**Expected runtime contract:** 60 market features = 56 quantitative features + 4 time features; 16 account features; 76 unstacked observation features.

## Fix 2: Invalid OPEN actions skipped risk management

**Problem:** With `max_positions=1`, an OPEN action while a position was already open became a silent no-op. Because trailing management was guarded by `intent == 'HOLD'`, the invalid action also skipped trailing SL/TP updates.

**Fix:** Open-position risk management now runs whenever a position exists, regardless of the selected action. Protective stops are still checked before action execution.

## Fix 3: PPO configuration was silently overridden

**Problem:** `config.BATCH_SIZE` was 2048, but `train_agent.py` changed the live model to 1024 after construction. This made experiment configuration and actual training behavior disagree.

**Fix:** Removed the post-construction override. PPO now keeps `BATCH_SIZE` and `N_EPOCHS` from the model constructor.

## Fix 4: Version metadata drift

**Problem:** v4.4 source comments and log paths remained after the next version's changes, including a hard-coded `v4.4.log` path and a stale v4.1 startup message.

**Fix:**

- Set `RUN_VERSION` to `version4.5`.
- Derive the log filename from `RUN_VERSION`.
- Use the configured version in startup output.
- Align extractor defaults with the live 16-feature account state.

## Deliberately not changed

The following are experiments, not confirmed code bugs:

- Adding an explicit CLOSE action.
- Changing `MIN_HOLDING_STEPS` from 48.
- Changing GAE or PPO hyperparameters.
- Reintroducing 5-minute features.
- Replacing the current rolling normalization.

These need controlled A/B runs after the runtime fixes so their effects are not mixed together.
