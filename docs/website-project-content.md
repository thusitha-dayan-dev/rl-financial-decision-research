# ThusithaLabs project content

Prepared 28 November 2026 for the existing **Reinforcement Learning Financial Decision Research** card. Keep **Experimental** status. This is ready-to-paste editorial content, not a claim that the live website was updated. Field names below follow the rendered Local Explorer case-study structure; they are not a verified CMS/database schema.

## Project fields

- **Title:** Reinforcement Learning Financial Decision Research
- **Suggested slug:** reinforcement-learning-financial-decision-research
- **Status:** Experimental
- **Suggested category:** AI & Machine Learning
- **GitHub:** https://github.com/thusitha-dayan-dev/rl-financial-decision-research
- **Documentation:** https://github.com/thusitha-dayan-dev/rl-financial-decision-research/blob/main/README.md
- **Live demo:** Leave blank. The repository provides local evidence tools and a synthetic PPO demonstration; no trading application is deployed.
- **Research period:** Dated milestones from September–November 2026; public release prepared 28 November 2026. Earlier undated versions are documented separately.

## Short description

An experimental Python research platform comparing recurrent PPO and Double DQN for BTCUSDT futures decisions. Combines delayed execution, trading-cost and funding accounting, chronological evaluation, and reproducible diagnostics. Completed studies have not established a profitable strategy.

## Technologies & Libraries Used

Python · PyTorch · Stable-Baselines3 · sb3-contrib · Gymnasium · NumPy · pandas · scikit-learn · Matplotlib · CUDA · Git · GitHub

## Project Overview

I developed a research workflow to investigate whether reinforcement-learning agents can make useful WAIT, LONG and SHORT decisions in Binance BTCUSDT USDT-M futures simulations. The work compares recurrent policy learning with value learning and tests how execution timing, transaction costs, funding, historical context and evaluation design affect the conclusions. The project demonstrates research software engineering and transparent reporting of negative results; it is not a live trading product.

## Problem Statement

Learning a trading action is different from discovering a repeatable economic advantage. A model can learn synthetic patterns or improve a prediction metric while still losing after fees, slippage and funding. Backtest reliability also depends on causal inputs, realistic action timing, chronological partitions and avoiding repeated selection on already-used data.

## Engineered Solution

Built a modular research pipeline with guarded dataset access, multi-timeframe features, a native execution environment, recurrent PPO and Double DQN experiments, and saved evaluation ledgers. Frozen checkpoints and deterministic action traces support diagnostics that compare decisions and counterfactual trade outcomes without presenting hindsight choices as executable strategies.

## System Architecture Design

Historical inputs pass through feature engineering and closed-candle history construction before entering a delayed-action trading environment. Recurrent agents request WAIT, LONG or SHORT; execution occurs on the following close under the study's position, cooldown, fee and funding rules. Evaluations save actions, rewards, equity, funding and trade ledgers. Separate analysis modules verify artifact identities, reconstruct original trajectories and report results against fixed study criteria.

## Implemented Functionality

- Multi-timeframe feature preparation with 60 native market features.
- Hourly-history recurrent PPO baseline with 28 days of completed hourly context.
- Recurrent Double DQN comparison across three seeds at one million training transitions each.
- Delayed requests and explicit native execution, fees, funding and position constraints.
- Chronological development evaluations under base and stress costs.
- Synthetic action-learning checks kept separate from market profitability evidence.
- Saved-action replay, counterfactual entry diagnostics and sampled eligible-WAIT analysis.
- Hash-bound reports, preserved predecessor documents and a current research decision ledger.
- A standard-library command for inspecting and verifying the published evidence summary without market data or checkpoints.

## Engineering Challenges

The main challenges were keeping observations causal, matching requested actions to the next execution bar, reproducing recurrent evaluation paths, reconciling floating-point cash accounting and distinguishing isolated trade outcomes from sequential portfolio returns. A further challenge was maintaining coherent research history while preserving failed gates and keeping reserved outcomes inaccessible to ordinary development work.

## Technical Decisions

Used recurrent architectures to represent historical context and a delayed-action wrapper to make request/fill timing explicit. Retained model/scaler pairs and source identities for repeatability. Used fixed budgets and chronological comparisons rather than selecting whichever seed, threshold or checkpoint looked best after evaluation. Built a separate public summary tool so visitors can inspect the evidence without running research training or accessing local market datasets.

## Results & Verification

The three-seed BTC Double DQN study completed one million transitions per seed, but all 18 evaluated streams lost after costs. A later eligible-WAIT diagnostic reproduced all 342 original mandate paths and examined 8,197 sampled WAIT memberships alongside 2,547 executed entries. Both constant directions had negative estimated mean outcomes in all nine stress-cost WAIT cells. These dependent development observations do not establish a profitable strategy or prove that every conditional signal is unlearnable. Internal replay and saved-arithmetic checks passed for that diagnostic; independent review remains pending before promotion.

## Lessons Learned

Reliable financial ML requires more than a larger model or a better training score. Execution semantics, data availability, cost accounting and a defensible economic hypothesis are central to evaluation. Preserving negative findings helped separate engineering correctness from evidence of an edge and prevented repeated experiments from being mistaken for independent confirmation.

## Research Evolution & Timeline

- **Early versions:** Explored recurrent trading policies and shaped rewards. The v4 reset simplified the action space and centered reward on account equity.
- **19 September 2026:** Documented feature scaling corrections, including timeframe-specific rolling windows, volume transformation and preservation of trend direction.
- **7–14 October:** Consolidated data/execution and learning evidence, strengthened dataset-access boundaries, and separated synthetic learning capability from failed market transfer.
- **Mid-to-late October:** Tested representations, account state, matched learning designs and CLOSE behavior; preserved interrupted runs and recovery evidence separately from scientific conclusions.
- **1 November:** Completed the reward-alignment comparison without consistent economic improvement.
- **7–10 November:** Completed daily/hourly/15-minute history comparisons and matched BTC/ETH/SOL studies. The cross-market comparison contained nine fits and 54 negative-net evaluation streams.
- **10–17 November:** Compared recurrent Double DQN against PPO, examined WAIT decisions and feature usefulness, then completed joint-feature cash and eligible-WAIT coverage diagnostics. None established a profitable strategy.
- **17 November:** Stopped an options-expiry candidate at source feasibility because the required primary methods could not be established. No market-data acquisition or model training followed from that prerequisite.
- **28 November:** Prepared this public source/evidence showcase, with a detailed version catalogue and a runnable generated-data demonstration.

The repository's [detailed research timeline](https://github.com/thusitha-dayan-dev/rl-financial-decision-research/blob/main/docs/RESEARCH_TIMELINE.md) explains each stage's changes, motivation, conclusions and remaining uncertainty. Historical data coverage is different from the research period.

## Source Availability

The original research repository is private. This public showcase includes selected original training, feature engineering, network, simulation and diagnostic source, along with protocols, conclusions and file provenance. Full market datasets, trained checkpoints and the complete working history remain in the private repository. A separate synthetic PPO example lets readers run a small software demonstration locally; it does not reproduce the original market studies.

## SEO

**Title:** RL Trading Research with PPO & Double DQN | ThusithaLabs

**Description:** Explore a Python and PyTorch research project comparing recurrent PPO and Double DQN for BTC futures, with cost-aware evaluation and transparent results.

## Publishing notes

Update the existing project rather than adding a duplicate card. Use the new public repository and its main-branch documentation links above. Enable the case-study link once its page exists. Keep the Experimental badge and the profitability limitation in the card and case study. The actual results chart can be used with its reset-mandate/development-data caption. The exact admin field mappings still require the website source or CMS schema. This document supplies content; it does not claim that the live website has been updated.
