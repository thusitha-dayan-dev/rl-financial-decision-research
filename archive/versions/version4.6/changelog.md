# Version 4.6 — causal execution and reward contract

Date: 2026-09-28

Fixes the confirmed defects in the v4.5 root-cause audit. The configured run version is now `version4.6`, with `RESUME_FROM_CHECKPOINT=False`. Old model and evaluation files were preserved. A full 2M-step training run has **not** been launched.

## Execution timeline

1. The policy observes completed candle t and account equity at its close.
2. A valid entry executes at that close with the configured spread, slippage and fee. This retains the existing close-execution convention.
3. Funding accrues once for the interval, using exposure and rate at its start. Default funding remains zero.
4. Advance to candle t+1 and process its gaps/SL/TP exactly once, using stops established before that candle. A guard also makes an accidental repeated check harmless.
5. For surviving positions, update extrema and tighten the trailing SL only when position age reaches `MIN_HOLDING_STEPS`. The new level applies to the following candle. A new trailing level is capped at the current close so it cannot be placed beyond the market.
6. Apply liquidation or final episode settlement, then calculate reward and return the matching observation and info.

Protective SL and TP remain active during the trailing freeze. TP now stays at its original entry-based level; the second block that moved the target every mature candle was removed. This deliberately implements the documented fixed-target rule. The existing ATR floor, fee estimates, and nearest-to-open resolution when both SL/TP are touched in one candle remain simulator assumptions; OHLC bars do not reveal the intrabar path.

`REENTRY_COOLDOWN_STEPS` now controls reentry independently of the trailing-age setting. Invalid OPEN actions while already at the position limit follow the same automatic risk-management path as HOLD.

## Reward and observations

- Reward uses `100 * log(E_after / E_before)` for the actual returned transition, including terminal settlement. The optional entry shaping coefficient remains zero in config.
- Funding and liquidation do not add a second artificial penalty after already reducing equity.
- Insolvency terminates the episode, with a log floor and the existing reward safety clip. At positive equity without shaping/clipping, episode rewards telescope to the total log-equity return.
- Peak equity and account histories use the settled equity. Calling `step()` after an episode ends requires `reset()`.
- Signed standardized `volume_ratio` features remain signed. The final symmetric `FEATURE_CLIP_RANGE` still applies to network features. Existing processed parquet files can be used; no regeneration is needed for these changes.

## Evaluation and reproducibility

- Added `configured_env_kwargs()` for shared leverage, position limits, holding/cooldown rules, entry penalty, taker/maker fees and spread across training and both evaluators.
- The training factory now honors its explicit partial-fill argument. Deterministic evaluators continue to use zero partial-fill probability by default.
- `evaluate.py` handles Discrete(3) actions, loads version-specific model/normalizer paths, and uses terminal info captured before VecEnv auto-reset. Price and equity curves include the same initial/final endpoints.
- Professional evaluation uses the same endpoint prices and post-transition position snapshots. Exposure percentages describe sampled end-of-bar positions, not exact intrabar holding time.
- Trade `slippage` and summary `slippage_cost` are now round-trip dollar costs: entry plus exit displacement multiplied by quantity. `exit_slippage_per_unit` preserves the price displacement separately. Gross PnL is before fees and funding, at the executed fill prices.
- Fresh PPO construction receives the configured random seed. Importing `train_agent.py` no longer redirects stdout or opens a training log; the CLI still logs normally.
- New tests are exempted from the existing `*.py` ignore rule. Other pre-existing local changes were preserved.

## Validation completed

`python -m unittest discover -s tests -v`

- 18 regression tests passed, covering long/short retrospective stops, freeze activation, protective exits/gaps, blocked actions, independent cooldown, terminal rewards, reward telescoping, funding, liquidation, reset, signed features, cost units, shared configuration and both evaluation paths.
- Stable-Baselines3 `check_env` passed as part of the suite.

`python tests/validate_v46.py --only smoke`

- 256 PPO timesteps on real training data with two Windows spawn subprocesses and the production feature extractor/LSTM architecture.
- Short smoke settings: 64-step rollouts, batch size 64, two epochs, CPU. Production training hyperparameters were not changed.
- Policy weights updated and all parameters remained finite.
- Saved paired model/VecNormalize checkpoint and final smoke model, then reloaded the final pair into fresh subprocess environments and replayed 70 steps per environment, including reset boundaries.
- Smoke artifacts are under `models/version4.6/smoke/`, separate from production checkpoints and final models.

`python tests/validate_v46.py --only baselines`

- 12 complete validation runs, each 43,186 transitions: flat, always-long, always-short, and random seeds 42/43/44, with real costs and zero costs.
- Every reward matched its returned equity transition; reward sums matched final log returns within 1e-6; all terminal positions settled.
- Held-out test data was not used for these runs.

| Policy | Real-cost return | Zero-cost return |
|---|---:|---:|
| Flat | 0.00% | 0.00% |
| Always long | -25.29% | -0.02% |
| Always short | -25.75% | -2.40% |
| Random, seed 42 | -27.87% | -5.79% |
| Random, seed 43 | -30.04% | +1.57% |
| Random, seed 44 | -26.21% | +1.14% |

These are simulator sanity baselines, not a trained v4.6 strategy. Costs still make unselective trading lose money. The fixes establish a consistent environment; they do not establish predictive edge or future profit.

Results: `validation/baselines.csv`, `validation/training_smoke.json`. These generated files remain local under the existing CSV/JSON ignore rules. The validation runner and regression tests are in `tests/`.

## Next run

Start fresh from the repository root:

```powershell
python train_agent.py
```

It uses `config.py` (`RUN_VERSION=version4.6`, 2M-step target, PPO) and new normalization statistics. Do not resume a v4.5 model/normalizer as if it were trained on the corrected transitions and signed features.

Training evaluates on validation and only saves a best model if it meets the existing positive-return, Sharpe and drawdown checks. A final model can exist even when no model qualifies as best. `evaluate.py` defaults to the current version's `best_model`; for the final model, set `MODEL_NAME='ppo_btc_trader_final'`. Reserve the held-out test run until the validation experiment is selected.

PPO/GAE/entropy/dropout settings and architecture were not tuned in this fix. Entry filtering and profitability remain subjects for fresh controlled training and comparison against these baselines.
