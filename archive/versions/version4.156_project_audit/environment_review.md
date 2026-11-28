# Environment, reward and economic audit

Independent review by `/root/v156_environment_audit`, 2026-10-19.

**No new reward-sign or cash-ledger root cause was established. One previously known simulation bias is still inherited by the active market task, and the root generic evaluators retain interface/reporting defects.** These findings do not turn any failed economic gate into a pass. The accompanying [JSON receipt](environment_review.json) records all findings, scope limits and SHA256 hashes of 44 inspected source/text files.

This review read AGENTS, root status, the data-use registry, v155 progress and the v154 protocol first. It used source and saved Markdown/JSON only: no parquet/DB/NPZ payload, model load, inference, training, test discovery/execution or process change. Only these two v156 audit files were written. The v155 ledger was PARTIAL / NOT_READY when read; this is not a later runtime-state assertion or a final readiness review.

## Which implementation is actually active

The scientific environment inherits `v155 adapter -> v121 RiskEnv -> v113 FrameEnv -> root CryptoTradingEnv`. The root environment, config, selective normalizer, v113 core and v121 risk core hashes match their v141 pins. The v155 adapter and evaluation sources are byte-identical to v141 at inspection. This verifies these inspected identities, not all source/runtime/inventory pins.

| Property | Root defaults | Active inherited market contract |
|---|---|---|
| Maker / taker fees | 1 / 4 bps | 2 / 5 bps, overridden in v113 core:36 |
| Observations | 60 market + 17 account | 60 market + 17 account + four literal-zero risk slots |
| Position | 8% equity margin, leverage 3, one position | Same |
| SL / TP | 1.5 / 3 times max(ATR, 0.5% price) | Same |
| Holding / cooldown | 48-bar trailing freeze / 48-bar post-exit cooldown | Same; protective exits are immediately active |
| Training boundaries | Configurable root sampler | Native deterministic per-seed/rank/reset-ordinal start plan, cap 1024 |
| Friction stress | Configurable | `friction_mult=2` doubles spread/slippage, not fees/funding |
| Reward | Log marked-equity change; configurable extra shaping | Extra shaping zero; historical signed funding |
| Evaluation | Generic root helpers | Dedicated v141/v155 evaluator with carried recurrent state and frozen own normalizer |

The active frontend comparison deliberately retains same-close entry, native stops/funding, hardclip transform and risk OFF. The separately implemented next-open adapter is historical experimental code, not this active task. A fix that changes economics in only the new frontend arm would invalidate retained-control matching.

## Confirmed findings

### ENV-01 — P2 — Extra gap surcharge even when there is no opening price gap

Current [trading_env.py:703](../../trading_env.py#L703) classifies `open <= long_stop` (short symmetric) as `gap_sl`, including equality. Trailing can set the stop exactly to the prior close at lines 763–771. Lines 498–502 then multiply slippage by 1.5 solely because the exit was labelled `gap_sl`, in addition to the separate actual-gap multiplier at lines 399–404.

A long stop=prior close=next open=100 therefore receives the extra factor despite zero open-close discontinuity. The saved Sept29 generated reproduction records 0.15000000596 exit slippage versus ordinary stop slippage 0.1, an additional 1.19898092747 units. This is a source-confirmed, previously known unresolved defect, not a newly run test.

It affects fills, rewards and future account trajectories whenever reached, and remains active through inheritance. The old audit counted 17 events and $17.77949 effect on its **old v4.7** path, against a $2340.02739 loss. Those numbers cannot be transferred to v141. No affected-event count or v141/v155 counterfactual was performed. Repair requires a distinct versioned economic decision; no in-place alteration is recommended during retained-control matching.

### ENV-02 — P2 — Root evaluators drop recurrent subclass state

[trading_evaluator.py:156](../../trading_evaluator.py#L156) and [evaluate.py:101](../../evaluate.py#L101) recognize recurrence only when the exact class name is `RecurrentPPO`. Every subclass has a different name; its fallback `predict(obs, deterministic=...)` call omits previous recurrent state each step. `EntryActorPPO(RecurrentPPO)` at v141 entry_policy.py:80 is a concrete existing subclass.

This is a latent generic-evaluator interface defect established by the branch conditions, without running a policy. Root training/loading currently creates the exact RecurrentPPO class, while active v141/v155 evaluation.py:22–27 explicitly carries state and starts. Thus it does **not** establish that current v141 results were evaluated incorrectly. An 81-field versioned model may also fail root schema checks before reaching this branch. Before reusing root evaluators with subclasses, use a supported type/capability check and a bounded state-carrying regression.

### ENV-03 — P3 — Reported exposure is post-bar occupancy

trading_evaluator.py:188–207 counts the position after stops and settlement, then labels these counts long/short/flat exposure at lines 318–322. A position opened at t and stopped during t+1 is counted flat for that interval. The saved Sept29 fixture demonstrates a one-trade path reported 100% flat.

This affects reporting only, not account PnL or active scientific gates. Label the measure end-of-bar occupancy, or separately record beginning-of-interval exposure. Exact intrabar time exposure is not available from OHLC.

### ENV-04 — P3 — Calmar definitions disagree and standalone annualization is off by one

trading_evaluator.py:243–252 annualizes arithmetic mean returns; evaluate.py:238–241 uses CAGR with `len(equity)` in the denominator. An N+1-point equity curve has N elapsed return intervals. The same curve therefore has inconsistent reported Calmar values, and the standalone annualization uses the wrong count.

This is a known root reporting issue. Active v141/v155 gates use literal net and maximum drawdown, not Calmar. A shared documented metric implementation should precede reliance on these reports. Separately, both root Sortino implementations use standard deviation of negative returns; that convention differs from all-period target downside RMS and should be disclosed, not treated as a cash-loss mechanism.

## Accounting and reward conclusions within this scope

Entry subtracts margin and entry fee (trading_env.py:624–657). Open equity adds locked margin plus liquidation-valued PnL (439–466). Signed funding debits cash once and is accumulated per position (416–437); its inclusion in the closed-trade net is a reporting reconciliation, not a second cash debit (504–545). For ordinary finite positive-price paths, closed trade net is executed-price gross minus fees minus signed funding. Reported slippage is already embedded in executed prices; subtracting it again is incorrect.

With zero shaping, positive equity and inactive clipping, raw reward at 927–936 is `100 log(E_next/E_previous)` and sums to `100 log(E_final/E_initial)`. Insolvency flooring and +/-1000 clipping are explicit exceptions. Training return normalization deliberately changes reward scale; evaluation disables reward normalization and checks raw reward against saved equity in v141 evaluation.py:45–62.

No fresh independent ledger replay was done here. The source checks are supported by scoped historical evidence: v68 independently passed synthetic reward/boundary/normalization/GAE/gradient/Adam checks; v142's final independent saved-result receipt verifies literal economics, reward, terminal traces and repeated arrays. The v68 reward oracle began with environment-reported equity and was not itself an independent fill ledger proof.

The old forced-close-plus-time-limit-bootstrap problem is **repaired in current code**, not an outstanding finding. Current 903–919 separates true termination from sampling truncation: sampling retains holdings, while data/session/liquidation/insolvency settles. The reciprocal session horizon is observed at 847–850; the random sampling limit is not. EntryActorPPO inherits native rollout collection rather than replacing the time-limit bootstrap path. Historical scoped tests support that integration, without proving every future state.

## Timing, risk and evaluation limits

- Entry observes close t and fills at that same close plus modeled friction. This is an explicit timing assumption; it is not measured execution after candle delivery. Stops process only t+1, prior stop levels are used once, and trailing changes activate next candle. Earlier stop-cost lookahead is avoided by prior completed-candle ATR at 490–495.
- Both-barrier candles use proximity to the opening price to choose a first hit (721–755). OHLC cannot establish actual ordering. TP touches are deterministic maker fills without spread/slippage; gap TP may get opening-price improvement. These are uncalibrated execution assumptions, not proof of lookahead in the current feature pipeline.
- Spread is `price*spread_pct + ATR*.05`; base slippage is price*5 bps with stop/gap factors, independent of actual depth/queue/fill evidence. Lot/tick rounding, venue maintenance tiers and exact liquidation mechanics are not modeled. No assertion is made about current Binance account commissions or fills.
- Marked equity prices a hypothetical immediate taker exit, even where an eventual TP uses maker cost. This changes interim reward timing; final cash uses actual modeled executions.
- Risk OFF leaves actual ATR, active stop/target and favorable-extremum slots at zero. The native 17 account fields still include position/age/cooldown/equity information. Full instantaneous risk state is not guaranteed reconstructible; v123 already tested the four explicit risk fields without consistent market improvement. That uncertainty does not justify repeating the closed study or calling missing risk fields a proven loss cause.
- The active evaluator starts each block flat at 10000 with zero recurrent state, uses its own frozen final normalizer and raw rewards, reads terminal info before vector reset, keeps adverse termination outcomes, and checks action/entry/ledger/reward/funding identities. Existing v142 verification is scoped completed evidence; no fresh independent frozen per-step snapshots or payload verification are claimed here. Final v155 integration/readiness remains outside this review.

## Prior economic evidence stays unchanged

v142 remains **NO_CONSISTENT_MARKET_TRANSPORT**: all 72 unique policy streams have negative net and negative gross at executed prices, and only seed42 passed its relative comparison. Executed-price gross already includes friction, so this is not a frictionless counterfactual. Adequate registered training/trade support did not produce a successful economic candidate.

v123 remains **NO_CONSISTENT_IMPROVEMENT**, with all 72 final streams negative. Its final_review.json records completed scoped independent review; those exclusions do not reopen the completed review.

v17 already tested cost removal and two full-cost exit variants on fixed signals. Its original completion review recorded a reviewer usage-limit interruption, but the later [v75 R1 closure](../version4.75_research_access/review_closure.md) completed independent source/saved-artifact review with no actionable discrepancy in that scope. The bound backlog receipt records 72 portfolios, 12 exact native curves/original trade-field comparisons, 16,986 trades and maximum ledger residual $0.00031789171043783426. The v156 [closure check](v17_review_closure_check.json) also records four v17 text/JSON hashes matching the v75 bindings. The v75 exclusions—fresh environment execution, raw-feature generation, external clock/fill authentication and exhaustive venue verification—remain limits, not a reopened pending review. Those cost-removal results remain sensitivity diagnostics, not calibrated attainable returns. v79's failed synthetic economic gate and v82's separate next-open implementation also remain historical evidence rather than the next queue.

Continuity correction: the first v156 environment report mistakenly treated v17's original interrupted review as current. Its exact prior Markdown/JSON bytes are preserved in `pre_review_correction/` with the parent mapping. This corrected report follows the later v75 closure; no new scientific check or experiment was performed.

The new contribution is source-current mapping of those findings and limitations to the actual inherited task, plus the generic recurrent-subclass evaluation defect. No single dominant cause of losses, profitable policy, new scientific result or readiness promotion follows from this audit.

