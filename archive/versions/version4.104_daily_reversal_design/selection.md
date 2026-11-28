# Decision: one daily volume-conditioned reversal falsification

2026-10-13. User authorized selecting an appropriate next hypothesis and preparing its bounded test. The objective is still a potentially profitable BTCUSDT USDT-M model. No qualifying candidate currently exists.

## What is new

Question: after a below-normal-volume completed UTC day, does taking the opposite side of that day's price move for the next day provide stable cost-covered returns on the already consumed TRAIN calendar?

This is a new deterministic decision contract using existing OHLCV, not a new feature source, a repair to PPO, or evidence that earlier models lacked volume. New here means no equivalent fixed daily reversal/low-volume entry schedule was found in the scoped protocol/source search. It does not imply statistical independence from the many prior studies on the same market history.

## Prior work checked

| Completed work | Why this is not a rerun; limitation retained |
|---|---|
| v4.28 channel/volume breakout, v4.29 attribution | Channel crossing of preceding24h high/low; continuation; event-timed entries. Reversed-direction control retained the breakout schedule. New rule uses one fixed UTC daily decision, prior daily return sign and below-normal daily volume, without a channel event. Existing failure stays failed. |
| v4.30/v4.32 funding contrarian rule | Uses extreme last-settled funding, not price-return/volume timing. No funding threshold or September confirmation reopened. |
| v4.24/26/27 fixed/selective horizons | Supervised unconditional/selected prediction; not this deterministic daily event rule. Reused price information and 24h holding do overlap, so this is not independent evidence or a new horizon search. |
| v4.64 activity/flow bundle | Existing models had volume and tested extra flow/trade activity. New study asks about an explicit interaction in a fixed policy, not absence of information. |
| v4.65-72 calibration/netting/continuation | No selected winners, fitted filter, threshold calibration or account continuation model used here. |
| v4.100-103 premium feasibility | Failed source route remains closed. No missing-bar relaxation, alternate downloads or source composition. |
| v4.75 and later learning reviews | Completed scoped reviews remain complete. No optimizer/entropy/layer work or historical review debt is recreated. |

## Alternatives and choice

1. Repeat trend/breakout or choose winning historical subgroups: rejected; existing studies already constrain these, and choosing winners would be outcome-driven reuse.
2. Intraday first/last-half-hour momentum: literature motivates it, but effective session definition and actual paper construction were not fully accessible; inventing a profitable clock after inspecting this dataset would be unsuitable. Not selected.
3. Daily low-volume reversal: selected for one cheap falsification. Transparent rule, existing permitted data, no fitted model, no new network collection and a directly testable directional/volume interaction. Its economic evidence transfers imperfectly to BTC Futures, so selection is based on testability and conceptual novelty, not a demonstrated probability of profit.
4. Stop market research: still a valid outcome. A single bounded exploratory probe is justified under the user's continuing research request; failing it does not authorize another arbitrary rule sweep.

## External motivation and limits

Bianchi, Babiak and Dickerson (2022) study daily reversal jointly with detrended trading volume across cryptocurrency pairs; their findings are stronger in smaller and less liquid assets. Source: [authors' publication page](https://www.whitesphd.com/publications/pub3/) and [publisher article](https://www.sciencedirect.com/science/article/pii/S0378426622001418), DOI10.1016/j.jbankfin.2022.106547. These primary-source descriptions were inspected; full accepted PDF was unavailable through the tool. The proposed BTC time-series rule is an adaptation, NOT a replication of their cross-sectional portfolios. Neither our30daymedian nor Binance execution assumptions are attributed to that paper. Base volume is an activity proxy, not measured liquidity or order-book imbalance. Taker execution here is not market making or actual liquidity provision.

For the unselected intraday alternative, [Shen, Urquhart and Wang (2022)](https://onlinelibrary.wiley.com/doi/10.1111/fire.12290) report first/last-half-hour predictability using a volume-based session definition. The inspected abstract does not establish an arbitrary UTC open/close rule for Binance; full session construction was not verified.

No cited empirical return or statistical significance is transferred to this project. The only proposed mechanism is temporary price pressure under low activity; actual order flow, inventory risk and causality would not be identified by a successful backtest.

## Deliverable boundary

[protocol.md](protocol.md) fixes the candidate, controls, timing, accounting, budget and failure branches before any new outcomes. This stage writes/reviews the design and implementation plan; no new market rows or results. Implementation plus synthetic and independent readiness checks precede its one replay. A successful development screen could justify further review only, never release reserved TEST/September or authorize a market PPO fit by itself.
