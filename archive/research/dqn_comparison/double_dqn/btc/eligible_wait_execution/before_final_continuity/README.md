# BTCUSDT hourly RecurrentPPO baseline

The root entry point is **[btc_baseline.py](btc_baseline.py)**. It trains one BTCUSDT USDT-M perpetual policy from scratch using the date-matched BTC recipe. The actual fit function, model construction, schedule, checkpoint saving and normalizer saving live in **[baseline_model.py](baseline_model.py)**. This is the reference model used in the [completed BTC pattern/action comparison](research/btc_range_reentry/report.md). Its profitability has not been established.

Current solution search: implementation and bounded execution of the [eligible-WAIT protocol](research/dqn_comparison/double_dqn/btc/eligible_wait_design/protocol.md) are authorized. Read [execution receipts](research/dqn_comparison/double_dqn/btc/eligible_wait_execution/) for the actual state. Full native parity precedes new branch outcomes. No new predictor or RL fit, and no profitable model is established.

The separate [synthetic Recurrent Double DQN study](research/dqn_comparison/progress.md) finished with correct profitable direction across all seeds and inconsistent WAIT. Only seed 43 passed all gates. Seed 44 also missed WAIT on the original loss-only training rows; the [settlement trace](research/dqn_comparison/double_dqn/settlement_trace/report.md) found overvaluation even immediately before the known loss. The [boundary readout](research/dqn_comparison/double_dqn/boundary_trace/report.md) found it extended deep into the WAIT range.

## Run from the repository root

Use the existing project Python with PyTorch, CUDA (for training), SB3 and sb3-contrib installed.

```powershell
python -B btc_baseline.py check
```

This read-only check validates the source contract, reads the permitted BTC fit partition, rebuilds its hourly calendar, loads the three existing BTC model/normalizer pairs on CPU and resets an evaluation environment. It does not train a model. Existing [BTC reference checkpoints](research/ppo_eth_sol/BTCUSDT/runs/matched_history/) are available for seeds 42, 43 and 44. Each seed directory contains final.zip, normalizer.pkl, fit.json and saved development evaluations.

For a separately intended fresh GPU fit:

```powershell
python -B -u btc_baseline.py train --seed 42
```

Choose seed 42, 43 or 44. One command trains one seed for **1,048,576 transitions**, eight environments, 64 PPO updates. Outputs are new, exclusive directories under models/btc_hourly_baseline/seed_<seed>/<seed>/ with a model, normalizer and fit metadata. The two-level layout keeps the data and code contracts at the parent level as expected by the saved-pair verifier. An existing run directory is preserved. The [completed three-market comparison](research/ppo_eth_sol/final_readout/report.md) retains all nine checkpoints. None of the three markets passed the after-cost gate.

## What the baseline actually uses

| Component | Implementation and behavior |
|---|---|
| Model and optimizer | [Root fit](baseline_model.py), [RecurrentPPO settings and observer](research/reward_alignment_execution/runner.py). MlpLstmPolicy, separate 128-unit actor and critic LSTMs, two 128-unit policy/value layers, gamma 0.999, GAE lambda 0.95, learning rate 3e-5, batch 2,048. |
| Network | [Base extractor](custom_networks.py) and [calendar/pending-action extractor](research/ppo_quarter_hour_detail/policy.py). The class name QuarterExtractor is shared by both history arms. The bound hourly input table determines the arm. Original qualified class names are needed to reload checkpoints. |
| Features and data | [Indicator code](feature_engineering.py), [futures and funding builders](experiments/build_futures_dataset.py), [funding events](experiments/build_funding_dataset.py), [guarded BTC partition loader](research/ppo_eth_sol/train.py), [closed-candle history transform](research/ppo_quarter_hour_detail/inputs.py). Decisions every 15 minutes with 28 days of history containing 672 distinct completed hourly candles. Training uses 45,581 decision rows from 2020-11-09 through 2022-02-26, plus earlier candles for history. |
| Environment and actions | [Base environment](trading_env.py), [execution corrections](research/reward_alignment_execution/execution_base.py), [finite mandate and cost adapter](research/reward_alignment_execution/adapter.py), [request-to-next-close timing](research/ppo_quarter_hour_detail/timing.py), [environment assembly and evaluation](research/ppo_quarter_hour_detail/jobs.py). WAIT, LONG and SHORT, with one position, fixed execution rules and historical funding. |
| Observations and rewards | 60 market and 22 account/state values, three pending action values and one calendar lookup key. [Market normalization](selective_normalization.py) with the adapter's fixed log-equity reward and reward normalization disabled. Use the scaler saved with each seed. |
| Contracts | [Data access](research_access.py), [registry](research/data_use_registry.json), [dataset hashing](artifact_contract.py), [base defaults](config.py), [registered BTC recipe](research/ppo_eth_sol/BTCUSDT/runs/matched_history/sources.json). Runner and adapter settings govern the matched recipe. |

## Why this model

Hourly history reduced losses for two seeds in the daily/hourly comparison. Seed 43 lost more. The registered decision was NO_CONSISTENT_IMPROVEMENT. The subsequent hourly/15-minute comparison also returned NO_CONSISTENT_IMPROVEMENT. Hourly was selected as the common reference across markets. The synthetic WAIT/ENTER target improved some synthetic decisions. No BTC result qualified it for inclusion in this baseline. See the [daily/hourly result](research/ppo_hourly_detail/final_readout.md), [hourly/15-minute result](research/ppo_quarter_hour_detail/comparison_readout.md) and [synthetic result](research/ppo_candle_pattern/participation_boundary/report.md).

The [frozen gradient diagnostic](research/ppo_candle_pattern/boundary_gradients/report.md) and [matched synthetic weighting test](research/ppo_candle_pattern/boundary_weight/report.md) found better boundary WAIT with profitable ENTER preserved, but only one of three seeds passed the full weighting gate. The [matched fit-coverage comparison](research/ppo_candle_pattern/boundary_coverage/report.md) retained profitable ENTER but failed to recover WAIT in the previously empty interval.

The [fresh full-action confirmation and BTC audit](research/ppo_candle_pattern/fresh_protected/report.md) is complete. All three frozen protected actors got 35/35 profitable and 37/37 WAIT groups correct on new synthetic episodes. BTC baseline training uses a joint categorical PPO loss and executed both directions in every seed. The specific synthetic adaptation defect is absent from the BTC recipe. Attribution of BTC losses to a broader loss of directional skill remains open. Close this synthetic check and retain the BTC baseline pending distinct market evidence.

## Repository layout

The root Python files support the BTC baseline. [back/](back/README.md) holds the former root training/evaluation scripts, superseded utilities and scratch code. The supported package paths under research/, experiments/ and versions/ are also used for source verification, imports or saved artifacts. Keep them with the root files. data/ and models/ hold local inputs and outputs. tests/ contains regression checks, including historical suites. [Current decision](research_status.md) · [Full project history](docs/BTCUSDT_Project_Research_Report_SI_2026-11-05.md) · [Forward plan](docs/BTC_RL_Forward_Plan_SI.md).

The [separate BTC Double DQN study](research/dqn_comparison/double_dqn/btc/progress.md) completed the user-selected 1M-step comparison. All 18 DQN streams lost after costs. The [native WAIT-margin readout](research/dqn_comparison/double_dqn/btc/wait_audit/report.md) found no consistently profitable retained entry set. Deferring one entry and then following the same frozen DQN passed the fixed criteria in 4/12 later cells and none in block 3. Close the rule. [Continuation result](research/dqn_comparison/double_dqn/btc/wait_continuation/report.md). The [whole-trade peer agreement test](research/dqn_comparison/double_dqn/btc/peer_wait/report.md) passed 0/12 later cells. Pause entry-filter changes.

[BTC fit-data correlation matrices and heatmaps](research/dqn_comparison/double_dqn/btc/feature_correlations/report.md) cover stored columns and the 60 native market features before running normalization.

[BTC pre-entry feature/outcome screen](research/dqn_comparison/double_dqn/btc/feature_outcomes/report.md) used 2,547 saved entries and chronological selection. Both selected single-feature rules failed all later economic cells; recurring all-feature associations remain exploratory.
