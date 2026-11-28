# Reinforcement Learning Financial Decision Research

**Recurrent learning · causal market inputs · execution simulation · evidence-driven evaluation**

A Python research project investigating how recurrent agents learn financial decisions and whether those decisions survive trading costs. Built around Binance BTCUSDT USDT-M futures, with matched ETH/SOL comparisons, synthetic learning controls, and detailed diagnostics of WAIT, LONG and SHORT behavior.

**Status: Experimental. A profitable market strategy has not been established.** The engineering and research results are presented together, including negative findings and unresolved questions.

[Research timeline](docs/RESEARCH_TIMELINE.md) · [Conclusions](docs/CONCLUSIONS.md) · [Source guide](docs/SOURCE_GUIDE.md) · [Version catalogue](docs/VERSION_CATALOG.md) · [Website case study](docs/website-project-content.md)

## What this project demonstrates

- Feature engineering across multiple candle resolutions, with causal history alignment and explicit warm-up rules.
- Recurrent PPO and recurrent Double DQN implementations, including sequence replay, burn-in and terminal bootstrap handling.
- Trading simulation with delayed actions, fees, slippage, funding, position constraints and saved accounting traces.
- Chronological development comparisons across seeds and cost conditions, with fixed decision rules.
- Diagnostics separating implementation correctness, synthetic learning ability and actual market economics.
- Reproducible evidence packaging: original source snapshots, historical protocols and conclusions, and SHA-256 provenance.

```mermaid
flowchart TD
    A["1. Candles and funding"] --> B["2. Causal market features"]
    B --> C["3. Completed-candle history"]
    C --> D["4. Recurrent PPO or Double DQN"]
    D --> E["5. Next-close execution"]
    E --> F["6. Account and trade ledgers"]
    F --> G["7. Base and stress evaluation"]
    G --> H["8. Evidence and research decision"]
```

The diagram reads **from top to bottom**. Each step is explained below so the workflow remains readable without opening the graphic.

| Stage | What happens | Why it matters |
|---|---|---|
| Inputs | Historical candles and funding records supply market and settlement information. | Price movement alone does not describe net trading returns. |
| Features | Indicators are calculated from available observations, scaled and aligned across timeframes. | Future information must not enter the decision state. |
| History | The reference exposes hourly candles from 28 completed UTC days. | The agent can examine temporal context while respecting availability boundaries. |
| Learning | PPO learns a recurrent policy; Double DQN learns recurrent action values through replay. | Different learning recipes can be compared under a common economic task. |
| Execution | A requested action is processed at the following close, subject to position rules. | The agent cannot trade retrospectively at the close used to make its decision. |
| Accounting | The simulator saves equity, executed trades, fees, funding and rewards. | Reported performance can be reconciled with economic events. |
| Evaluation | Final policies run on later development blocks under base and stress costs. | A favorable training score or single seed is insufficient. |
| Decision | Saved results are checked against the study's fixed criteria. | Failed gates remain failed; limitations and unresolved questions stay visible. |

## Research question and scope

The central question is whether an agent can identify useful **WAIT, LONG and SHORT** decisions after realistic execution costs. A successful implementation must first handle causal inputs and account cashflows correctly. A successful trading hypothesis must additionally demonstrate positive economics under the specified evaluation criteria. The project measures these separately.

BTCUSDT USDT-M futures is the principal research setting. ETHUSDT and SOLUSDT were included in a matched generalization study. Synthetic markets are used as controlled learning tests: a known artificial signal can reveal whether a learner acquires the intended behavior, but it cannot establish that the same opportunity exists in actual markets.

## Feature engineering and observation design

The [original feature pipeline](archive/feature_engineering.py) works across 5-minute, 15-minute, hourly, four-hour and daily candle resolutions. Its indicator families include trend and momentum, volatility/range, volume/flow and cyclical calendar information. Examples include EMA distances, MACD, RSI, ATR, volume ratios and cumulative volume delta. Feature selection and environment filtering determine the final native schema; not every intermediate indicator becomes a policy input.

Scaling is part of the design. The pipeline uses timeframe-specific rolling windows, a log transformation for volume ratios, bounded oscillator transformations and clipping. Some trend features use standard-deviation scaling without mean subtraction to preserve directional information. Raw prices and ATR remain available for execution calculations while the environment separates execution fields from the learned feature matrix.

The matched hourly reference uses **60 market features**. Its 86-value observation combines those with **22 account fields, three pending-action indicators and one history lookup key**. A separately bound history table supplies the completed-candle tensor. This avoids describing the entire history tensor as just another scalar feature. See the [source guide](docs/SOURCE_GUIDE.md) for construction and normalization modules.

## Training recipes and comparison design

| Component | Hourly recurrent PPO reference | BTC recurrent Double DQN |
|---|---|---|
| Learning approach | Recurrent actor/critic policy learning using SB3/sb3-contrib | Recurrent action-value learning with a separate target network |
| Recorded seeds | 42, 43, 44 | 42, 43, 44 |
| Transitions per seed | 1,048,576 | 1,000,000 |
| Temporal representation | History-aware feature extractor and LSTM | History-aware feature extractor and LSTM |
| Training data handling | On-policy rollouts | 65,536-transition FIFO replay |
| Recurrent replay | Not applicable to the PPO rollout recipe | 16 burn-in steps, 16 loss steps, 16 sequences per update |
| Evaluation endpoint | Saved final reference policies | Final policies; no best-checkpoint selection |

The DQN recipe uses gamma 0.999, Adam at 0.0001, Huber loss and a hard target copy every 100 updates. Its exploration probability falls from 1.0 to 0.10 over the first 200,000 transitions. Each seed completed 3,875 updates. Burn-in reconstructs recurrent context before loss calculation, while terminal masking prevents bootstrapping beyond an episode boundary.

These are **complete recipe comparisons**, with different transition budgets and learning mechanisms. They do not isolate one optimizer or architecture change. The [original BTC protocol](archive/research/dqn_comparison/double_dqn/btc/README.md) records the budgets, support requirements, relative-improvement rules and absolute economic criteria.

## Execution, reward and evaluation

In the reference study, decisions are requested on a 15-minute clock and executed on the following close. Position eligibility, minimum holding time, re-entry cooldown, stops/targets and finite episode boundaries affect what a request can actually do. WAIT in the original environment is not a command to flatten an existing position.

The study adapter uses fixed position sizing, three-times leverage, historical funding and explicit fee assumptions. Base and stress conditions assess the sensitivity to friction. Fees and funding affect account equity; slippage is already reflected in execution prices, so it must not be subtracted a second time when interpreting executed gross returns. Reward and final accounting must be read in the context of the specific registered study.

For the BTC DQN comparison, each final policy is evaluated on **three later development blocks × two cost settings**. With three seeds, this produces **18 streams**. Each stream contains **19 separately reset mandates of 1,024 steps**. A mandate is a finite simulation episode with its own starting capital, not a continuation of one compounded trading account.

These periods had already been used for development. Different seeds, cost paths and overlapping timestamps are not independent fresh-market confirmations. The reports therefore distinguish descriptive comparisons, economic gates and remaining uncertainty instead of presenting the best cell as an out-of-sample success.

## Research period and evolution

The documented milestones in this export span **19 September–17 November 2026**; the public release was prepared on **28 November 2026**. Earlier v1–v4 records exist, but an exact project start date is not established by the selected records. Research dates are distinct from historical market-data coverage.

The project evolved from shaped rewards and continuous actions to equity-based rewards and discrete decisions; then to data/accounting corrections, controlled learning studies, matched recurrent-history comparisons, cross-market evaluation, and decision-level diagnostics. The [detailed timeline](docs/RESEARCH_TIMELINE.md) explains what changed, why it changed, what each stage found, and what remained unresolved. The [full document catalogue](docs/VERSION_CATALOG.md) preserves the available version-by-version details, including interrupted work and subsequent recoveries.

## Selected results

| Study | Completed scope | Finding |
|---|---|---|
| BTC recurrent Double DQN | 3 seeds × 1,000,000 transitions; 18 evaluation streams | All 18 streams lost after costs; `NO_CONSISTENT_IMPROVEMENT` |
| Matched BTC / ETH / SOL PPO | 9 fits; 54 streams | Every stream lost; neither altcoin consistently improved on BTC |
| Daily / hourly / 15-minute history | Separate registered comparisons | No consistent improvement across the required seeds and costs |
| Joint 60-feature cash predictor | Frozen Ridge models; 12 later cells | 1/12 passed; every stress cell lost |
| Eligible-WAIT coverage diagnostic | 342 native paths; 8,197 WAIT samples + 2,547 entries | Both constant directions lost on average in all nine stress cells |
| Options-expiry source feasibility | Six bounded primary-document requests | `SOURCE_NOT_ESTABLISHED`; stopped before market-data acquisition |

![Saved BTC PPO versus Double DQN results](docs/assets/btc-comparison.png)

[Open the chart at full resolution](docs/assets/btc-comparison.png). The same values are available below without relying on the image:

| Seed | PPO base | DQN base | PPO stress | DQN stress |
|---|---:|---:|---:|---:|
| 42 | -48.96 | -95.03 | -89.12 | -162.31 |
| 43 | -62.92 | -29.19 | -126.33 | -51.39 |
| 44 | -51.16 | -55.80 | -100.53 | -83.30 |

Values are mean net USDT per reset mandate. Some DQN comparisons reduced the loss, but none of these seed/cost aggregates became positive. Relative improvement and absolute profitability are different claims.

The chart reports **mean net USDT per separately reset mandate**, not compounded portfolio performance. It aggregates three development blocks for each seed/cost setting; overlapping observations are not independent evidence. [Chart source and regeneration](docs/CONCLUSIONS.md#reading-the-comparison-chart).

The final decision is to retain the baselines and negative gates. More fitting requires a distinct economic premise and a separately specified protocol. The expiry route remains stopped pending accessible primary methods. Independent review of the eligible-WAIT and joint-cash work remains pending before promotion.

## Public scope and private original repository

**The original research repository, `RL-Model-Trading`, is private.** This is a separately created public showcase with a clean Git history. It contains selected original source and research documents, a source manifest, and a runnable synthetic demonstration.

The private repository retains the full working history, market datasets, model checkpoints, normalizer artifacts, detailed run outputs and operational records. Those assets are not included here. Original repository visibility was checked on 28 November 2026; no visibility change was made.

| Area | Purpose | Runnable here? |
|---|---|---|
| [`src/rl_research/`](src/rl_research/) | New, small public feature/environment/PPO demonstration | Yes, using generated candles |
| [`archive/`](archive/) | Actual original training, features, networks, simulator, diagnostics and historical reports | Source inspection; original research launchers require excluded data/contracts/artifacts |
| [`portfolio/`](portfolio/) | Structured findings and a standard-library evidence reader | Yes, without ML dependencies |
| [`provenance/`](provenance/) | Original-to-public path mapping and exact file hashes | Yes, identity verification |
| [`docs/`](docs/) | Timeline, conclusions, source map and ready-to-paste website content | Documentation |

The synthetic demo uses six features and a small CPU recurrent PPO. Its target-inventory actions and simplified accounting differ from the original 60-feature mandate environment. It demonstrates software behavior; it does not reproduce the million-step market studies. See [reproducibility boundaries](docs/REPRODUCIBILITY.md).

## Quick start

Python 3.11 or newer. No API keys, exchange account or market-data download is needed.

```bash
git clone https://github.com/thusitha-dayan-dev/rl-financial-decision-research.git
cd rl-financial-decision-research
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` on Windows PowerShell, or `source .venv/bin/activate` on macOS/Linux. Then:

```bash
python -m pip install -e .
python scripts/verify_export.py
python portfolio/research_summary.py --verify
python -m unittest discover -s tests -v
python -m unittest discover -s portfolio -p "test_*.py" -v
python -m rl_research.train --steps 2048 --output outputs/demo
```

The demo writes a saved model and JSON evaluation ledger to a new output directory. It refuses to overwrite an existing run. The step budget must be a multiple of 64, between 64 and 65,536. For a short software check, use `--steps 128 --output outputs/smoke`.

### What the public demo does

1. Generates a seeded OHLCV series locally and calculates six causal features after warm-up.
2. Trains a small CPU recurrent PPO in a simplified next-close target-inventory environment.
3. Saves the trained model, reloads that artifact and resets recurrent state for evaluation.
4. Evaluates on a different generated series and writes an accounting ledger.

The output directory contains `model.zip` and `report.json`. The report records the training/evaluation step counts, initial/final equity, per-step cashflows, dependency versions and checkpoint SHA-256. Generated outputs are Git-ignored. A positive synthetic result would still not be evidence of a profitable BTC strategy.

The demo's actions target FLAT, LONG or SHORT inventory. It does not implement the original mandate's full holding/cooldown, stop/target, margin or historical-data machinery. Use it to inspect feature timing, delayed fills, model persistence and accounting; use the archive and reports to study the original research implementation.

To inspect the evidence without installing ML packages:

```bash
python portfolio/research_summary.py --json --verify
python scripts/verify_export.py
```

## Reading the original implementation

Start with the [source guide](docs/SOURCE_GUIDE.md). Key entry points:

- [Feature engineering](archive/feature_engineering.py): indicators, scaling, per-timeframe windows and output preparation.
- [PPO baseline fitting](archive/baseline_model.py) and [model factory](archive/research/reward_alignment_execution/runner.py).
- [Recurrent Double DQN agent](archive/research/dqn_comparison/double_dqn/btc/agent.py) and [market training/evaluation controller](archive/research/dqn_comparison/double_dqn/btc/market.py).
- [Original simulator](archive/trading_env.py), [mandate adapter](archive/research/reward_alignment_execution/adapter.py) and [next-close timing](archive/research/ppo_quarter_hour_detail/timing.py).
- [Hourly/quarter-hour history encoder](archive/research/ppo_quarter_hour_detail/policy.py).

Historical documents retain their original wording and links except for five approval passages translated into English; see provenance/english_translation.json. Old “next” instructions, optimistic intermediate claims and launch commands are historical context; the [current conclusions](docs/CONCLUSIONS.md) govern interpretation. Links to excluded private artifacts may not resolve in this export.

## Verification and limitations

Public checks cover feature causality, delayed fills, terminal settlement, fee/funding reconciliation, Gymnasium behavior, evidence integrity and a saved-model synthetic smoke run. These checks establish the tested software behavior. They do not constitute independent scientific review or fresh market confirmation.

Consumed validation is development evidence. Reserved test and September outcomes retain their original access gates and are not included. No live execution integration is provided. No open-source license is granted in this release; public visibility alone does not grant reuse rights.

Created by **Thusitha Dayan** · [ThusithaLabs](https://thusithalabs.me/)
