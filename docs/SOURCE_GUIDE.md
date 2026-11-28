# Source guide

There are two clearly separated code surfaces: the actual archived implementation and a newly written generated-data example. The archive contains 78 original Python files; the manifest identifies every file and its origin. Nothing in the new demo is claimed to have produced the historical market results.

## Feature engineering and state construction

| Source | Responsibility |
|---|---|
| [feature_engineering.py](../archive/feature_engineering.py) | EMA, MACD, RSI, ATR, ADX, volatility, volume/flow and calendar inputs; per-timeframe scaling, clipping and feature removal |
| [config.py](../archive/config.py) | Legacy/shared configuration, including feature windows; effective experiments additionally bind their own settings |
| [candles.py](../archive/research/ppo_calendar_history/candles.py) | Completed-calendar history construction |
| [inputs.py](../archive/research/ppo_quarter_hour_detail/inputs.py) | Daily, hourly and quarter-hour history views |
| [custom_networks.py](../archive/custom_networks.py) | Original custom feature-extractor architecture |
| [policy.py](../archive/research/ppo_quarter_hour_detail/policy.py) | History lookup binding and history-aware extractor |
| [selective_normalization.py](../archive/selective_normalization.py) | Selective market normalization, separate from account fields |

The native reference has 60 market features. In the matched hourly study its observation has 86 values: 60 market, 22 account, three pending-action indicators and one history-lookup key. The history tensor is bound separately. Do not infer the final effective recipe from legacy root config alone.

## Training and evaluation

| Source | Responsibility |
|---|---|
| [baseline_model.py](../archive/baseline_model.py) | Root hourly recurrent PPO fitting and artifact identity |
| [btc_baseline.py](../archive/btc_baseline.py) | Baseline command entry point; private artifact dependencies |
| [runner.py](../archive/research/reward_alignment_execution/runner.py) | ObservedPPO, deterministic CUDA setup and study-specific hyperparameters |
| [jobs.py](../archive/research/ppo_quarter_hour_detail/jobs.py) | History-bound environment, fit and checkpoint verification |
| [agent.py](../archive/research/dqn_comparison/double_dqn/btc/agent.py) | Recurrent Q network, replay buffer, burn-in, Double DQN targets and update |
| [market.py](../archive/research/dqn_comparison/double_dqn/btc/market.py) | Fixed-budget three-seed market controller, epsilon schedule and evaluation |
| [pinned runtime](../archive/research/dqn_comparison/double_dqn/btc/runtime/) | The DQN study's separately frozen runtime source, kept distinct from current root files |

The original BTC DQN recipe used eight environments, 65,536 replay transitions, 16 burn-in steps, 16 loss steps, 16 sequences per update, gamma 0.999, Adam 0.0001, Huber loss and hard target updates every 100 updates. Three seeds each completed 1,000,000 transitions and 3,875 updates. PPO controls used 1,048,576 transitions. This is a comparison of complete learning recipes with unequal transition budgets, not an isolated optimizer ablation. See the [original protocol](../archive/research/dqn_comparison/double_dqn/btc/README.md).

## Execution and research diagnostics

| Source | Responsibility |
|---|---|
| [trading_env.py](../archive/trading_env.py) | Price/account state, position lifecycle and execution accounting |
| [execution_base.py](../archive/research/reward_alignment_execution/execution_base.py) | Study execution behavior |
| [adapter.py](../archive/research/reward_alignment_execution/adapter.py) | Finite mandates and explicit in-memory frame binding |
| [timing.py](../archive/research/ppo_quarter_hour_detail/timing.py) | Next-close request timing |
| [research_access.py](../archive/research_access.py) | Dataset-purpose access checks; registry and permissions remain private research dependencies |
| [feature_outcomes](../archive/research/dqn_comparison/double_dqn/btc/feature_outcomes/) | Feature/side-outcome screening |
| [joint_cash_screen](../archive/research/dqn_comparison/double_dqn/btc/joint_cash_screen/) | Joint-feature frozen cash-prediction experiment |
| [eligible_wait_execution](../archive/research/dqn_comparison/double_dqn/btc/eligible_wait_execution/) | Coverage diagnostic, native-path parity and saved outcome verification |

## Runnable public example

- [features.py](../src/rl_research/features.py): generated OHLCV and six causal features. It does not claim the original 60-feature schema.
- [environment.py](../src/rl_research/environment.py): next-close target inventory with explicit fees, funding and terminal flattening. FLAT/LONG/SHORT are target positions, whereas the original WAIT does not mean “flatten”.
- [train.py](../src/rl_research/train.py): bounded CPU RecurrentPPO, model save/reload and evaluation on a different generated path.
- [test_pipeline.py](../tests/test_pipeline.py): future-mutation causality, timing, cash hold, terminal fees, accounting and environment contract tests.

The demo has no exchange access, liquidation/margin model, partial fills, original stop/target rules, cooldown, real funding history or full history encoder. Its reward is log equity change. Its purpose is to make a small portion of the engineering inspectable and runnable, without exposing the private research data.
