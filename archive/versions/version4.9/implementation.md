# v4.9 — episode boundaries and account observations

Implemented 2026-09-29 after the forensic audit. This version corrects two
training contracts; it is not a claim that the policy has become profitable.

## Changes

1. **Random sampling caps preserve the continuation state.** At an episode cap,
   holdings, cash, stops, cooldown and marked equity are identical to the same
   step on an uncapped path. The environment returns `truncated=True`, and SB3
   bootstraps the terminal observation with the ongoing critic LSTM state.
   There is no synthetic exit fee or forced cooldown at that boundary. The next
   sampled episode resets its account and recurrent state normally.
2. **Dataset/session ends settle and terminate.** Positions close once at the
   last available candle before a gap or dataset end. Their costs are included
   in the final reward; `terminated=True` prevents a continuation-value addition.
   Liquidation remains terminal. If a sampling cap coincides with a session end,
   the terminal settlement takes precedence.
3. **The finite session horizon is observable.** A new account channel is
   `1 / (1 + session_end - current_step)`. This is the configured offline segment
   settlement schedule, not the random sampling cap. It reaches 1 at settlement.
   Dataset gaps are treated as boundaries of separate offline trading tasks;
   this horizon must not be mistaken for a prediction of future exchange outages
   or a directly deployable live-market feature. A live task would need its own
   known settlement schedule/continuing-task definition.
4. **Account ratios bypass running observation normalization.**
   `MarketVecNormalize` normalizes/clips only the market prefix. All bounded
   account features pass through unchanged, including final observations used
   for bootstrapping and inverse observation transforms. SB3's reward scaling,
   auto-reset behavior, serialization and running-stat synchronization remain.
   Full-size running moments are retained for SB3 compatibility; their account
   slice is never used to transform policy inputs.
5. **Lifetime trade count is replaced by a two-day entry window.** The account
   feature counts successful entries in `(t-192, t]`, divided by a bound derived
   from cooldown and maximum positions (four entries for the active settings).
   Old entries expire, so the feature cannot become permanently saturated just
   because evaluation ran for months. Lifetime trade counts remain in reporting.
6. **Fresh artifact contract and run directory.** Inputs are now **60 market +
   17 account = 77**. The contract records the normalization, boundary semantics,
   ordered schema, rolling window, and new normalizer source hash. Old whole-
   vector normalizers cannot resume silently. `RUN_VERSION` is `version4.9` and
   `RESUME_FROM_CHECKPOINT` remains `False`. Existing datasets remain under
   `data/processed/version4.7`; rebuilding market features is unnecessary.

The boundary treatment follows [Gymnasium's termination/truncation contract](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/)
and the installed [SB3 terminal-observation API](https://stable-baselines3.readthedocs.io/en/master/guide/vec_envs.html#vecnormalize).

## Verification

- **42 regression tests passed.** Includes existing accounting/execution/pairing
  tests, capped-versus-uncapped state equality for hold/long/short with costs and
  funding, simultaneous terminal/cap priority, real RecurrentPPO collection
  targets, normalizer serialization and old-normalizer rejection.
- The actual recurrent collector adds `gamma * V(terminal_observation)` only at
  sampling cutoffs. A fixed nonzero critic value makes erroneous bootstrapping
  detectable. Terminal accounts retain positions at sampling caps, and settle
  at actual session ends.
- **Production training smoke:** 512 steps, paired save, resume to 768, reload,
  then 256 evaluation transitions. Uses two Windows SubprocVecEnv workers, the
  production custom extractor and LSTM architecture, and reduced rollout/epoch
  settings. All policy parameters are finite; evaluation statistics remain
  frozen. The account/market schema is 77 as expected. All fixture data comes
  from a contiguous segment of the training split. Smoke `val` and `test` files
  are explicitly integration fixtures, not held-out performance evaluation.
- The smoke return was **-1.4549%**. A 768-step fixture run is evidence that the
  training/save/resume/evaluation path works, not evidence of a learned edge.
- **Full development-validation account stress:** 43,186 transitions and 589
  scripted long entries, with deliberately extreme account running moments.
  Raw versus normalized account maximum error is **0.0**, and account
  VecNormalize clip events are **zero**, including drawdown reaching 25.93%.
  Recent entry count reaches its legitimate window maximum on 2,735 steps;
  that is different from lifetime-count saturation and normalizer clipping.
  This uses scripted actions, not the old 76-input policy or a trained v4.9 policy.

Evidence:

- [Training smoke details](D:/Project/Final-ml/versions/version4.9/validation/training_smoke.json)
- [Full account path check](D:/Project/Final-ml/versions/version4.9/validation/account_path.json)
- [Regression tests](D:/Project/Final-ml/tests/test_v49_contract.py)
- [Implementation](D:/Project/Final-ml/selective_normalization.py)

## Run the fresh model

From `D:\Project\Final-ml`:

```powershell
python train_agent.py
```

This starts the configured 2,000,000-step fresh v4.9 run. Rollout completion may
slightly exceed that target. It writes to `models/version4.9` and
`versions/version4.9`. Smoke models are isolated inside
`versions/version4.9/validation/smoke_<timestamp>` and do not occupy the real
training directory. Do not resume v4.7/v4.8 weights under the new input schema.

Verification can be rerun with:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
python tests/smoke_v49_training.py
python tests/check_v49_account_path.py
```

## What remains unproven

No long v4.9 run or single-factor performance comparison was started here.
This combined implementation must not be used to attribute a future return
change to one individual fix. Account identity removes artificial RMS clipping;
it does not make short training episodes visit every long-account drawdown.
Window warmup and account reset distributions still differ, and existing
intentional bounded features (e.g. loss streak) remain bounded. Costs, network
dropout, action restrictions and market features retain their previous settings.
The separately measured false-gap surcharge and other audit findings are not
folded into these two contract fixes.

## Volume and order-book question

Current model inputs already contain volume information: `volume_ratio`,
`OFI_sma_10` from taker-buy/sell volume, and `cvd_14`, across retained timeframes.
The feature named OFI is a candle-aggregated executed-volume proxy, **not**
order-book event imbalance. Bid/ask depth, queued liquidity, cancellations and
historical spread/depth changes are absent from the current inputs.

Missing predictive information is a plausible additional cause of weak learned
edge; the audit has not established it as the cause. Existing OHLCV candles do
not uniquely determine the historical order book. Testing that hypothesis needs
timestamped data for the same instrument/venue and periods, causal alignment,
and a predeclared feature-family comparison on identical splits and costs.
Contract tests passing do not establish that available market inputs contain a
profitable signal, and adding more inputs does not establish that either.
