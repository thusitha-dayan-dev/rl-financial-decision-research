# ETH and SOL RecurrentPPO comparison

Stage: Hourly history selected after the completed BTC resolution study. The common-date hourly input check passed for BTC, ETH and SOL. The registered batch started on 9 November. [Launch and progress](progress.md). [Forward plan](../../docs/BTC_RL_Forward_Plan_SI.md). [Original market comparison plan](../ppo_calendar_history/README.md#step-3).

Keep the common PPO implementation, evaluation rules and cross-market comparison here. ETHUSDT/ and SOLUSDT/ are independent workspaces for each contract's input data, training-only scaler, checkpoints, evaluation traces and results. Record the recipe and data identity with every run. Compare the two perpetuals against a BTC reference with matching dates and execution assumptions.

Keep the first matched runs as baselines. If a market shows repeatable after-cost improvement with sufficient trades and acceptable drawdown across chronological blocks and seeds, put follow-up work under that symbol in a new run directory. Report both markets in the shared comparison even when only one advances.

## Historical acquisition

The 8 November download is restricted to Binance USD-M perpetual archives. The usable development endpoint is 2023-11-11 18:15 UTC. November ZIPs are transport envelopes; discard later rows before feature construction. The first ETH 15-minute monthly ZIP starts at 2020-01-01 00:00 UTC. SOL's first ZIP starts at 2020-09-14 07:00 UTC. Align usable dates after feature warm-up.

The [inventory](archive_inventory.json) lists 884 ZIPs (289,614,420 compressed bytes). Trade candles include volume and taker buys. Funding rates and 15-minute mark candles support settlement preparation. For each symbol there are 313 daily percentage-band depth ZIPs from January 1 through November 11, 2023. February 8 and 9 are absent from both listings. Keep depth separate from the fixed BTC input recipe. Acquisition verifies exchange SHA-256, size and CSV membership. Processed-data checks and supplemental archive identities are recorded below.

[Acquisition scope](download_scope.json), [verified progress](download_status.json), [download log](download.log). Rerun after the process exits with `python -B -u -m research.ppo_eth_sol.download` to reuse verified files. [Binance public data](https://github.com/binance/binance-public-data).

## Training inputs ready

Both development parquets are registered. The shared fit spans **2020-11-09 00:00 through 2022-02-26 19:00 UTC**, 45,581 consecutive decisions per instrument after indicator and 28-day calendar warm-up. The three later development blocks have 19,736, 19,736 and 19,756 rows each, with the original BTC embargoes. Each block supports all 19 scheduled 1,024-step mandates. The original BTC fit used a longer history; direct market attribution requires a BTC control fitted over these same dates.

[ETHUSDT parquet](ETHUSDT/processed/development.parquet) and [SOLUSDT parquet](SOLUSDT/processed/development.parquet) include warm-up and development rows. Use the partition loader for fitting so the optimizer and its observation scaler only receive fit dates:

    from research.ppo_eth_sol.features import load_partition
    fit = load_partition("ETHUSDT", "fit")
    eval_block = load_partition("ETHUSDT", "dev1")
    calendar_input = load_partition("ETHUSDT", "fit", include_history=True)

Use the matching symbol and partition for the causal OHLCV history. Form normalization statistics separately for each trained policy on its fit slice and freeze them for the later blocks. The base recipe produces 60 ordered market features; the mandate environment supplies 22 account/state fields. Both 28-day calendar resolutions pass input checks. Depth remains archived independently.

The final build recovered five missing SOL trade days using daily exchange ZIPs. Funding event slots and rates matched bounded exchange API history; exact settlement marks were available for only 35 events per instrument over the checked source histories. For older events the pipeline used the archived mark candle open at settlement, including daily 1-minute archives wherever the monthly 15-minute open was missing. These prices are proxies. Cashflow fields are execution-only. All features on the fitting prefix matched independent reconstruction from raw bars ending at the fitting cutoff. Both assets passed base-environment mandate checks across the four partitions and saved-data checks of delayed execution and frozen normalization at both costs and resolutions.

[Feature manifest, source hashes and partitions](feature_manifest.json) · [Saved-input verification](input_checks.json) · [Build and partition loader](features.py). Raw acquisition and feature preparation are complete. The runner below includes a fresh date-matched BTC control.

## Matched training runner

[Training and evaluation code](train.py) · [Budget, cost assumptions and decision rules](protocol.md) · [Regression tests](test_training.py) · [Previous document identities](training_baseline/mapping.json).

From the repository root, run the input checks without training:

    python -B -m research.ppo_eth_sol.train check --history hourly
    python -B -m research.ppo_eth_sol.train check --history quarter
    python -B -m unittest research.ppo_eth_sol.test_training

For the selected hourly recipe, the completed study used:

    python -B -u -m research.ppo_eth_sol.train run --history hourly

For the 15-minute recipe substitute `quarter` for `hourly`. The single controller serializes all nine CUDA fits and 54 evaluation streams, with independent models and normalizers in each symbol's `runs/matched_history/<seed>/`. Progress and logs go in `matched_run/`. On completion, `matched_run/result.json` contains all seeds, blocks and costs, the absolute gate versus flat HOLD and each altcoin's paired decision against BTC.

8 November verification: both history options passed schema, calendar availability, fit/evaluation bounds and mandate geometry on all three registered development instruments (24 instrument/partition/resolution combinations). Three focused regressions passed: incomplete BTC blocks launch before output creation; generated 64-transition CPU fit, checkpoint reload, six short evaluation mandates and rejection of a changed market contract; saved-fixture readout for nine endpoints and 54 streams with independent market gates. Scientific market training uses CUDA. The full-length matched batch finished. All 54 streams lost after costs. [Final results and decision](final_readout/report.md).
