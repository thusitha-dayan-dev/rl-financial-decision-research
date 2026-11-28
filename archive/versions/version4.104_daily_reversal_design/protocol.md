# Frozen daily reversal probe: one candidate, zero fits

## Scope and data

Use only `data/processed/version4.11/BTC_USDT_multi_tf_train.parquet`, development access checked by `research_access.require_access` before read/hash. Pin registry, dataset_manifest.json, exact TRAIN SHA256, source/tests/protocol and independent readiness receipt. No parent legacy runner or environment data loader; a version-local reader reads only close, volume, funding_event, funding_rate_event, funding_mark_price and timestamp index. No VAL/TEST/September, external candles, premium payload, collector, models or network.

Expected TRAIN:132938 contiguous15m UTC completed-close rows from2020-01-27 00:00 through2023-11-11 18:15. Reject unexpected schema, units, gaps, duplicates, nonfinite/negative volume or nonpositive close, invalid funding flags/rates/active marks. Use stored float64 conversions directly; no environment float32 reduction or feature transform. No extra pre-TRAIN warmup or interpolation.

Use unchanged earlier outer bounds as half-open index ranges: fold1[73133,93061), fold2[93061,112989), fold3[112989,132937). These come from v4.93/97 contracts, not fitted to new outcomes. Restrict new trade decision and both fills to the same fold; flat at each fold start/end. Shared final boundary row remains excluded. Daily descriptive support is not independent confirmation.

## Exact rule and timestamp ownership

Let T be a UTC midnight represented by a completed-close row t. The just-completed day has closes(T-24h,T], exactly96rows. Its price return is R=close[t]/close[t-96]-1. Its BTC base volume is V=sum(volume[t-95:t+1]). The volume reference is the median of exactly30 complete daily volumes strictly preceding that day: ranges(T-(j+1)*24h,T-j*24h] for j=1..30. Require all needed rows from t-2975 onward and price at t-96 inside TRAIN; no expanding-window substitute. Median must be positive. Zero current daily volume is an integrity stop, not a low-volume signal.

At T: if V < preceding30daymedian and R != 0, primary side is -sign(R); otherwise HOLD. Equality to median is HOLD. No thresholds tuned, no minimum return filter, no channel/funding signal, no fitted scalers. The30day convention is a fixed engineering choice, not an optimal estimate or paper replication.

Accept decision from completed T data; fill at raw close t+1 (00:15UTC). Exit raw close t+97 (nextday00:15UTC), exactly24hours after entry. These are hypothetical adverse-crossed fills, not certified execution. A signal at nextdaymidnight may be queued while old trade is open; at nextday00:15 close old position first, then enter the queued order. At most one position, no overlap; same-side consecutive positions pay both close/open costs, no hidden netting. Exit is precommitted, not based on the future signal. Reject any schedule with an endpoint outside its fold. Always report how many calendar days are structurally ineligible at edges/warmup; never trim dates based on returns.

## Accounting and controls

Each trial fixes quantity q=1/P where P is raw entryclose. Raw exitclose Q, side s=+1/-1, adverse crossing c=0.0001 or0.0005 per leg. Entry fill A=P*(1+s*c); exit B=Q*(1-s*c). Grossbps=10000*s*(Q-P)/P; crossingbps=10000*s*((A-P)+(Q-B))/P; feebps=5*(A+B)/P; fundingbps=10000*s*sum(event*rate*mark over entry<event<=exit)/P. Net=gross-crossing-fees-funding. At exit/entry sharing a settlement timestamp, event is charged to the closing trade only; the new trade begins strictly after that event. Maker2bps is not used; taker5bps per leg matches user. All active funding marks validated; known historical proxy limitations disclosed. No leverage, compounding, maker rebates or account-return claims. Closed-trade drawdown is not intratrade/margin risk.

Fixed arms, all reported at both costs and every fold:
1. PRIMARY low-volume reversal.
2. Unconditional reversal on every eligible nonzero-return day (volume-filter ablation).
3. High/equal-volume reversal on V>=median (complement, no promotion).
4. Same-primary-schedule opposite direction (continuation control).
5. Same-primary-schedule always LONG.
6. Same-primary-schedule always SHORT.
7. HOLD, zero exposure and costs.

Candidate/reversal/ablation definitions never change after outcomes. All arms share the same full eligible daily calendar as denominator; held-flat days contribute zero. Same-schedule controls isolate direction, while ablation/complement examine selection but have different exposure. Do not compare their trade means as if they had matched schedules. No automatic switch to the best control if primary fails.

## Outputs and frozen development decision

Save daily signals, volume predicate, schedules before calculating payoffs; then all seven arms x three folds x two costs=42 cells. Report eligibility, trades,LONG/SHORT counts, entry UTC weeks, costs/gross/net sums, per-trade mean/median, per-calendar-opportunity mean, win rate, closed-trade drawdown, longest loss streak, top-five-winner removed stress sum and per-month sums including empty months. Define entry week ID as floor(UTC entry timestamp seconds/604800), retaining the v4.97 epoch-week convention (not ISO weeks). Record same-schedule and ablation pooled differences. No percent-return conversion from summed notionalbps. No-trade means/medians/win rates are null with a reason; counts, sums, drawdown and loss streak are zero. Closed-trade drawdown uses cumulative net starting at zero and its running peak; loss streak counts strictly negative net, with zero breaking the streak. Monthly buckets use UTC entry date.

PRIMARY is an exploratory lead ONLY if all these predeclared conditions hold:
- At least60 primary trades and at least12 distinct UTC entry weeks per fold, with at least20 LONG and20 SHORT per fold. These are engineering support requirements, not proof of statistical power.
- Primary net strictly positive in every fold at BOTH costs.
- Pooled primary net strictly exceeds HOLD, opposite, alwaysLONG, alwaysSHORT and unconditional reversal at BOTH costs on the common eligible calendar. Beating the exposure-heavy ablation is intentionally a demanding activity-value requirement.
- At stress cost the pooled primary net remains strictly positive after removing its five largest positive trade contributions (remove all if fewer than5). This is a fragility screen, not a tradable filter or proof every tail strategy is invalid.

If support fails: INSUFFICIENT_SUPPORT, even if pooled profit is positive. Otherwise if any economic condition fails: NO_GO. If all pass: EXPLORATORY_LEAD_REQUIRES_NEW_CONFIRMATION_DESIGN, never a profitability claim. No formal p-value, profit probability, power claim or familywise confidence interval; repeated use of TRAIN remains an important limitation. All criteria, including failed support and economic conditions, are reported regardless of disposition.

## Budget, verification and stop conditions

One deterministic run; zero model fits; no parameter/seed/horizon/date sweep. Maximum30minutes walltime, one TRAIN read plus bounded verification reread, <=250MiB additional artifacts. No automatic retry/resume; source/readiness/data mismatch or timing/accounting violation stops before result acceptance and preserves partial receipts. Five-hour cooling is not due within this30minute budget; any later long study must separately apply5h/20min cooling.

Before access: synthetic prefix invariance, full-day membership/midnight, strictly previous30day volume, ties/zero return, invalid input, fold endpoints, pending overlap/shared boundary settlement, literal LONG/SHORT cost/funding, same-calendar controls, daily partition identity, no-trade support handling, gate failures, no-overwrite and protected/unknown access denial. Independent readiness binds exact source/tests/protocol/input hashes. Inspect processes; no duplicate fit/replay. Pin and preserve original sources and prior run results.

After run: independent literal cash ledger for every executed trial, totals/schedule/control reconstruction, source/data/artifact hash verification and separate final review. Arithmetic agreement uses absolute tolerance1e-7bps and zero relative tolerance; economic gate comparisons still use strict zero/difference, never a tolerance-based pass. No new data for that review. Future continuation: failure closes this exact hypothesis, without choosing a new rule automatically. Success permits only a separately justified robustness/confirmation design; old failed gates and reserved-data rules remain unchanged. Nothing here authorizes training or orders.
