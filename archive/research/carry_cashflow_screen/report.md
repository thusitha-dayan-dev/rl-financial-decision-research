# Fixed monthly carry cash-flow screen — complete

29 October 2026, Asia/Colombo. **Registered result: NO_CONSISTENT_ECONOMIC_SUPPORT.** The fixed always-enter monthly Spot-long/perpetual-short rule produced positive pooled simulated cash surplus, concentrated in the early period. It failed the prespecified consistency test. Do not promote this rule, train PPO on it, or call the historical pooled number a demonstrated deployable edge.

[Prospective protocol](protocol.md) | [Numerical registration](protocol.json) | [Result](work/result.json) | [All 270 cases](work/windows.json) | [Primary saved verification](verification.json).

## What was actually evaluated

Exactly 45 calendar windows, first-of-month 01:00 UTC entries from February 2020 through October 2023, closing next month at 01:00. No funding filter, model, parameter search or profitable-date selection. Each window starts with $1,000 Spot reference exposure and an equal-BTC USDT-M perpetual short. Positions do not resize within the month. Monthly close/reopen costs are both charged. This is a series of fixed-notional windows with capital resets, **not** an invested compounded equity curve.

Six cost scenarios were evaluated once: assumed Spot fees 5/10/15 bps per fill crossed with adverse execution friction 1/5 bps per fill; user-reported Futures taker fee 5 bps per fill. Primary = Spot 10 bps and friction 5 bps. Fees apply to each simulated execution notional. Primary collateral is 100% of entry Futures reference notional, plus Spot purchase/Spot entry fee and $100 reserve: about $2,101–$2,103 committed per window. Spot fee, account mode and execution quality remain unverified assumptions.

Funding is signed and evaluated only when the hedge is open, using exact timestamps. Of 4,107 funding events inside these windows, only three have current API exact marks; the rest use historical TRAIN proxies with associated 15m mark-range sensitivities. A funding-price lower scenario uses low mark for positive rates and high mark for negative rates. It is not a confidence bound or a worst case for all trading risks.

## Primary economic result

Amounts below are sums across fixed-notional windows, in simulated USDT. They are not actual account profits. Lower funding-price sensitivity is shown; entry/exit execution, fees and all other assumptions remain fixed.

| Fixed chronological group | Windows | Net cash after fees/friction/funding | Surplus after assumed 5% annual opportunity cost on all capital |
|---|---:|---:|---:|
| Feb 2020–Apr 2021, exits May 2021 | 15 | +354.35 | +223.33 |
| May 2021–Jul 2022, exits Aug 2022 | 15 | +58.08 | -73.47 |
| Aug 2022–Oct 2023, exits Nov 2023 | 15 | **-8.72** | **-140.25** |
| All windows | 45 | +403.71 | +9.61 |

The central funding proxy gives +406.19 pooled cash / +12.08 economic surplus; the upper sensitivity gives +409.30 / +15.20. Thus proxy-mark range choice does not repair the failed group consistency. All 45 windows were cash-flow computable and all three groups have 15, so support passes. Primary pooled economic surplus is positive but groups two and three are negative: the unchanged gate returns **NO_CONSISTENT_ECONOMIC_SUPPORT** before margin classification. This is a conservative screening decision, not proof of nonpositive population returns.

Twenty-eight of 45 months have positive lower-scenario cash surplus; only 12 beat the assumed capital benchmark. Primary cash surplus per committed capital-day, expressed on a simple annual scale, is approximately 13.52%, 2.21%, -0.33% for the three groups, 5.12% pooled. These are descriptive normalizations of reset windows, not CAGR, an available yield, or an expected future return. The 5% opportunity benchmark is explicitly hypothetical, not a verified risk-free USDT alternative. Even without that benchmark the last primary group loses after trading costs.

## Why the pooled number looks better than the later evidence

Primary pooled decomposition:

| Component | USDT |
|---|---:|
| Reference-price basis change | -2.02 |
| Adverse four-fill execution friction | -92.26 |
| Spot + Futures fees | -138.39 |
| Funding, lower price sensitivity | +636.38 |
| Net cash | **+403.71** |
| Assumed 5% capital opportunity cost | -394.10 |
| Economic surplus | **+9.61** |

Without funding, the same observed basis changes and four-fill costs give -232.67. The source of pooled gain is funding receipt, not profitable BTC direction prediction or favorable opening-basis accounting. About 68.5% of central funding income came from the first 15 windows. Later funding is weaker relative to costs and capital requirements. This is evidence of time-varying realized economics in this sample; it does not establish predictable regimes or a profitable causal timing filter.

## All cost scenarios, without selecting the best

Net cash with lower funding-price sensitivity; Futures fees fixed at 5 bps per fill. Spot fees are assumptions, not verified account rates.

| Spot fee / friction, bps per fill | Group 1 | Group 2 | Group 3 | Pooled |
|---|---:|---:|---:|---:|
| 5 / 1 | +396.28 | +96.36 | +31.00 | +523.65 |
| 5 / 5 | +370.47 | +72.80 | +6.56 | +449.84 |
| 10 / 1 | +380.16 | +81.64 | +15.72 | +477.52 |
| **10 / 5 primary** | **+354.35** | **+58.08** | **-8.72** | **+403.71** |
| 15 / 1 | +364.03 | +66.91 | +0.45 | +431.39 |
| 15 / 5 | +338.22 | +43.35 | -23.99 | +357.58 |

Lower-cost assumptions change the last group's cash sign. That is a fee/execution sensitivity, not permission to replace the registered primary or assume maker fills. At primary collateral, **none of the six cost scenarios** beats the 5% capital benchmark in groups two or three. This rules out interpreting the failure as merely one overly pessimistic primary fee choice under the tested assumptions. It does not establish that every alternative account arrangement or return objective is unsuitable.

## Capital and path risks

At the primary cost scenario, 100% collateral had no breaches of the registered hypothetical maintenance-plus-close-cost buffer; its minimum was +286.22 USDT. A 50% collateral sensitivity had **three breaches** (April 2020, February 2021 and October 2021), minimum -214.15. Reducing capital to make return ratios look larger is therefore not supported by that scenario. Its full-horizon cash figures remain conditional, not executable returns after a supposed liquidation. At 200% collateral no scenario breaches occur, but pooled lower economic surplus after the assumed capital benchmark becomes -177.92, versus +9.61 at 100%.

The hypothetical maintenance ratio is 0.5%, not a reconstruction of historical Binance maintenance tiers. No automatic Spot/reserve transfers, intrabar action or invented liquidation price is modeled. Therefore “no scenario breach” is not proof of actual liquidation safety. Binance distinguishes mark-based margin from transaction-price realized cash flow. [Official liquidation explanation](https://www.binance.com/en-AE/support/faq/detail/360033525271).

All mark candles required by the 45 windows are available: the unresolved November 10 mark gap is outside the calendar-defined final exit on November 1, rather than excluded by outcome selection. However, 160 interior Spot valuation bars are unavailable across 13 windows. These windows remain in cash-flow results because execution endpoints and fixed-position funding are observed; there is no missing-bar trading or silent window removal. Observed close-equity maximum drawdown in the primary scenario is about 1.11%, but it is **only an observed-path lower bound** on full drawdown, not a complete risk certificate. Actual fills, fees charged in BTC, lot rounding, transfer/venue/USDT risks and historical account constraints remain unresolved.

## What this changes, and what it does not

New evidence: a real economic cash-flow mechanism exists in these consumed historical data, but its strength decays across the registered periods and becomes highly sensitive to costs/capital. This is more specific than “PPO failed” or “BTC cannot be traded.” It also shows why funding rate alone is not a net-return metric. Perpetual funding is a payment on mark notional; future payments are not locked by the current displayed rate. [Official funding mechanics](https://www.binance.com/en/support/faq/detail/360033525031).

The earlier [CLOSE failure](../ppo_close_comparison/final_readout/report.md), [decision-value INSUFFICIENT_SUPPORT](../decision_value_design/readout/report.md) and [v30 directional funding failure](../../versions/version4.30_funding_signal/README.md) remain unchanged. This study has not recovered the original PPO model, tested a learned model or supplied independent confirmation. The calendar and costs were fixed before these cash-flow results; the market calendar was nevertheless already consumed development, not an untouched test set.

## One justified next task, not an automatic launch

**Task:** Causal carry participation screen.

**Objective:** Test whether information actually available before entry can identify when expected funding is sufficient for costs and capital, versus the just-completed unconditional monthly entry and remaining in cash. The unresolved question is predictability of usable carry, not whether realized funding exists.

**Priority:** High. **Thinking Level:** High. **Training Required:** No. **Code Changes:** Yes, isolated research only.

**Reason:** The new result shows a time-varying funding/cost margin; it does not show that this margin could have been known in advance. One fixed, causal funding estimator and a mechanically derived break-even participation rule can test that missing link without another PPO run or architecture change. Earlier v30 was a directional contrarian trade, not this hedged participation comparison. This is a new post-result hypothesis and must be labeled as such.

**Expected Evidence:** Predeclared timing/estimator/cost rule, no retrospective rate selection or threshold sweep; all eligible/skipped months and matched cash/unconditional controls; later-period net support and calibration limitations. Keep the current failure intact even if a new rule looks better. No holdout access or profitability promise. If causal selection cannot add credible value, close this carry branch rather than add model complexity.

**Approval:** Separate approval is required for this new hypothesis; it is not started. The current authorized screen is complete. Actual Spot fees and capital constraints would still be needed before deployment-oriented conclusions; do not infer them from favorable scenarios.

## Verification

Eight generated accounting/timing tests passed before market execution. The single screen completed 270 cases in about 1.60 seconds, with roughly 5.49 MiB of saved output and no cooling requirement. Primary alternative saved-ledger verification passed: 810 direct cash identities, 131,424 primary margin-bar checks, all 45 primary traces, source/protocol/input/completion identities, group aggregates and preserved registry/baseline bytes. The verifier uses direct signed cash movements and explicit event timing, rather than another policy run. Full-path verification is scoped to the primary cost scenario; all cost cases have direct cash and aggregation checks. No external independent reviewer is claimed. See [verification receipt](verification.json) and [ledger](progress.md).
