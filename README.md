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
flowchart LR
    A[Historical candles and funding] --> B[Causal features and completed-candle history]
    B --> C[Recurrent PPO / Double DQN]
    C --> D[Delayed execution and account state]
    D --> E[Equity, fees, funding and trade ledgers]
    E --> F[Chronological base / stress evaluation]
    F --> G[Fixed gates and diagnostic conclusions]
```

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
