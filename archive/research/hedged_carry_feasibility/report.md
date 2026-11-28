# Hedged carry feasibility assessment

Status: COMPLETE — **PROCEED to one paired-data readiness task; REJECT immediate model training or deployment.** This is a mechanism/data feasibility decision, not a positive expected-return finding. The user approved this assessment after the finite-class decision-value result. Scope: documents, source/manifest metadata and invented arithmetic only. No market payload, model inference, fit, trading replay or order was used.

## Decision and genuinely new question

The question is whether long BTC spot plus an equal-BTC short BTCUSDT USDT-M perpetual can earn enough signed funding and basis change to cover both legs' execution and committed capital. It is a distinct economic mechanism, not a repair of the original PPO. There is enough rationale and potential historical data availability to justify a small data-readiness step. There is **not yet an empirical Binance carry return estimate**, an executable hedge or a profitable candidate.

| Existing evidence | What it already answers | What it does not answer |
|---|---|---|
| [PPO CLOSE readout](../ppo_close_comparison/final_readout/report.md) | Six fits; all 72 policy streams negative net and executed-price gross; no consistent CLOSE improvement | Performance of a spot/perpetual hedge |
| [Decision-value readout](../decision_value_design/readout/report.md), [verification](../decision_value_design/readout/verification.json) | Both objectives chose WAIT across three folds; fixed class/stress-value optimum zero; INSUFFICIENT_SUPPORT | All signals, horizons or economic mechanisms are unprofitable |
| [v30 settled-funding rule](../../versions/version4.30_funding_signal/README.md) | A directional contrarian rule failed its promotion gate; 95 trades were all LONG; later gains mainly price movement | Collecting funding with long spot/short perpetual; v30 is not a cash-and-carry test |
| [Prior literature synthesis](../strategy_synthesis_20261028/report.md) | Carry identified as outside the original directional problem | Local carry profitability, account feasibility or live execution |

BIS studies spot/futures carry and relates its persistence to leveraged demand and limited arbitrage capital, with margin/liquidation risks. This supports a distinct mechanism worth examining. It does not establish future Binance perpetual profits; dated-futures convergence and perpetual funding are not interchangeable. [BIS, Crypto carry](https://www.bis.org/publications/working-paper-1087-crypto-carry).

## Exact cash-flow identity and what must be estimated

For fixed net BTC quantity `q > 0`, long spot with executed prices `S0, ST`, short a linear USDT perpetual with executed prices `F0, FT`, and funding settlement mark `Mk` and signed rate `rk`:

`PnL = q[(ST-S0)+(F0-FT)] + sum_k(q*Mk*rk) - fees - financing - other charges`

Define executable basis `B = F-S`. The price component is exactly `q*(B0-BT)`. This assumes both legs remain open, no quantity changes, and no liquidation/default. If fees reduce BTC inventory, hedge the net BTC received or explicitly account for the mismatch. Fee-asset conversion and lot rounding also matter. Equal USDT notionals at different prices need not mean equal BTC quantities.

When execution prices already include spread/slippage, do not subtract them again. When using reference prices, add friction on all four fills: spot entry/exit and perpetual entry/exit. Fee amounts use each fill's actual notional, not a permanently fixed initial notional. The constant-notional table below is only sensitivity arithmetic.

Positive funding pays the short; negative funding costs the short. Funding uses mark notional, and payment eligibility depends on holding at settlement. The default eight-hour interval can change. Perpetuals have no expiry settlement that guarantees basis convergence. [Binance funding rules](https://www.binance.com/en/support/faq/detail/360033525031).

Therefore neither the opening basis nor the currently displayed funding rate is a locked total return. Count funding and **realized basis change**, not opening basis as guaranteed profit on top of funding. A selection rule may use only information available before entry; future realized funding is a cash-flow outcome, not an entry feature.

## Fees and break-even sensitivity

User-reported Futures fees are maker 0.02% and taker 0.05% per fill. These were not independently verified against an account. The Spot-fee reply supplied no numerical rate; Spot maker/taker fees remain **UNKNOWN**. No assumed fee is recorded as the user's actual rate. No fee discount or maker-fill advantage is assumed.

Main illustration: Spot fee 10 bps per fill (0.10%, an assumption), Futures taker 5 bps per fill, four fills. Fees alone total 30 bps of an approximately unchanged leg notional. Add assumed friction of 1 bp/fill -> 34 bps total; 5 bps/fill -> 50 bps. These are scenarios, not measured execution costs or a worst-case bound.

| Assumed positive funding per 8-hour event | Assumed daily income | Break-even days, 34 bps costs | Break-even days, 50 bps costs |
|---|---:|---:|---:|
| 0.5 bp | 1.5 bps | 22.67 | 33.33 |
| 1 bp | 3 bps | 11.33 | 16.67 |
| 3 bps | 9 bps | 3.78 | 5.56 |

These are continuous-equivalent days, not guaranteed settlement dates. Actual first break-even requires a whole number of eligible payments (saved in [arithmetic.json](arithmetic.json)), and depends on the entry clock. Assumes constant positive rates, unchanged mark notional/basis, no financing and no liquidation. Zero or negative average funding does not pay positive costs absent favorable basis change. Actual variable funding needs the full signed sum; waiting longer can increase losses.

Spot fee sensitivity is material: at 5/10/15 assumed bps per Spot fill and 1 bp friction per fill, roundtrip costs are 24/34/44 bps. All 18 combinations of three Spot fees, two frictions and three funding assumptions are saved. They are a sensitivity grid, not policy optimization.

Example, entirely invented: $1,000 per leg, 90 payments of 1 bp over 30 days and constant mark notional generate $9 funding. Costs of 34 bps are $3.40, leaving $5.60 if basis is unchanged. If total committed capital is $1,600 ($1,000 Spot cash + $500 Futures collateral + $100 reserve), that is **0.35% over 30 days**, before opportunity cost. A basis widening costing 1% of initial leg notional changes net to **-$4.40**. An assumed 5% annual opportunity cost on all $1,600 is $6.58 over 30 days and changes the unchanged-basis economic net to about **-$0.98**. Opportunity cost is a comparison benchmark, not a charged loan fee for self-funded capital. None of these numbers is a forecast or recommended allocation.

## Capital and risk feasibility

Use total required capital (Spot purchase + separately posted Futures collateral + usable reserve) as the return denominator. Do not report a return on Futures margin alone as the hedge's total return. Actual account mode, available capital, fee treatment and margin arrangements remain unknown; no assumption that Spot gains automatically replenish Futures margin is permitted.

Delta cancellation does not eliminate a Futures margin call. For example, a $1,000 short with $200 collateral loses $200 after a 20% mark-price rise, before fees/funding. Maintenance requirements mean liquidation can occur earlier even if the Spot leg gains the same amount. This is an invented solvency illustration, **not an exchange liquidation-price calculation**. Mark price and maintenance requirements matter; trade-price candles alone cannot establish margin survival. [Binance liquidation protocols](https://www.binance.com/en-AE/support/faq/detail/360033525271).

Other unpriced uncertainties include unequal/partial fills, hedge leg timing, basis jumps, negative funding, adverse liquidity, transfer availability, exchange custody/counterparty failure, USDT value and auto-deleveraging. A single-exchange hedge does not diversify these risks. Reverse carry needs borrowed/short Spot and borrow costs; exclude it from the first feasibility scope. No capital deployment recommendation follows from this assessment.

## Data sufficiency and missing pieces

Registry [research/data_use_registry.json](../data_use_registry.json) was read before inspection. Only reports, source and manifest metadata were examined. The [v4.11 manifest](../../data/processed/version4.11/dataset_manifest.json) identifies a Futures-only instrument and consumed TRAIN from 2020-01-27 00:00 through 2023-11-11 18:15 UTC. The inspected manifest does **not** establish a verified paired Spot series. This is not a claim that no legacy Spot file exists anywhere.

| Input | Current evidence / limitation | Required before an empirical screen |
|---|---|---|
| Spot + perpetual transaction prices on common UTC intervals | Futures manifest exists; paired Spot identity not established | Verify instrument/source, timestamps, missingness, common calendar and causal decision/next execution timing |
| Realized funding, exact settlement time and mark | Existing [funding builder](../../experiments/build_funding_dataset.py) has these concepts, but floors sub-minute delays to 15m and fills some missing marks with archived 1m mark-open proxies | Preserve original times; distinguish actual settlement marks from proxies; no last-second settlement capture claim |
| Intrahorizon margin path | Candle close is insufficient | Mark-price path and explicit conservative collateral assumptions; unresolved intrabar ordering cannot be called safe |
| Historical executable spread/depth | Not established by the inspected artifacts | Use transparently stressed candle execution only for an exploratory screen; do not claim actual fills or maker execution |
| Fees, capital and margin mode | Futures rates user-reported; Spot rates and deployment constraints unknown | Keep scenarios until supplied; no account credentials needed |

Binance's funding-history endpoint exposes settlement time, rate and associated mark. Funding-info exposes interval adjustments; a current response is not a full historical configuration record. [Official API documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data).

Official archives provide daily/monthly Spot and Futures files with companion checksums; archives can be revised. Spot timestamps from 2025 onward use microseconds, so time units must be explicit if later extending scope. [Binance public-data repository](https://github.com/binance/binance-public-data). This supports historical-data feasibility, but specific file coverage/content has not been downloaded or certified here. No additional 24-hour live collection is required merely to investigate historical coverage.

Unknown paths remain denied under the current registry. A future task must declare exact new Spot/raw funding/mark sources and permitted consumed-development dates before payload access. Cached API pages can span protected periods; do not open whole mixed-range files under a TRAIN-only permission. Prefer separately bounded requests or an approved slicing procedure. Matching a new Spot series to old dates does **not** create an independent confirmation sample. Reserved TEST/September stay reserved.

## One recommended next task

**Task:** Paired Spot/perpetual data readiness.

**Objective:** Establish whether the already-consumed TRAIN interval supports an honest two-leg cash-flow screen, with exact funding provenance and explicitly identified execution/margin limitations.

**Priority:** High. **Thinking Level:** High. **Training Required:** No. **Code Changes:** No production changes; a small research-only data preparation script and data-use declaration may be needed in this next task.

**Reason:** This resolves the concrete missing input, rather than repeating failed PPO tests or fitting a carry predictor before establishing its target economics.

**Expected evidence:** One source/coverage table, admitted date/path list, paired timestamp/missingness counts, funding timing/mark-proxy inventory, fee scenarios and a proceed/reject data decision. No strategy selection or performance replay in this task. Stop if essential coverage cannot be established; do not start a collector, broader search or new training automatically.

Subsequent economic screening would require a fixed prospective protocol (entry information, cash-flow accounting, horizon, collateral, costs and failure interpretation). It is **not authorized or launched by this report**. Its key question would be net return on total capital versus flat/cash, after funding reversals and basis/margin stress. If that does not support an economic edge, reject this carry branch rather than add PPO complexity. Only a later supported, independent confirmation could justify paper execution; no live order follows automatically.

## Verification and limits

Primary checks: the exact two-leg payoff identity on three invented examples; 18 sensitivity combinations; constant-notional example arithmetic; preservation of predecessor root bytes. See [arithmetic.json](arithmetic.json), [verification.json](verification.json) and [baseline_mapping.json](baseline_mapping.json). Independent review was not performed or claimed. Browsing verifies documentary mechanics, not account rates, historical fills or returns. All earlier negative gates remain unchanged. See [ledger](progress.md).
