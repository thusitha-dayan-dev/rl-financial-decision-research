# v177 occupied-position CLOSE feasibility contract

Status: DESIGN ONLY, independently reviewed and accepted for a separately authorized isolated generated-only implementation. [Review receipt](final_review/review.json). Implementation and training are not complete or authorized by this receipt. This is a finite feasibility/design response to the user instruction to continue. It is not a runnable market experiment, training authorization, fitted candidate or profit forecast.

## Question and decision

Can the existing three-action PPO task gain an optional occupied-position close decision while keeping observation/head geometry, reward, automatic protection, costs and timing explicitly matched between a control and treatment? If the design can isolate this capability, permit only a separately approved isolated implementation with generated transition tests. If not, reject it; do not add more actions/features or launch a market sweep.

The eventual economic hypothesis would be: discretionary exit availability may permit cost-inclusive sequential decisions unavailable to the entry-only task. This has no demonstrated positive market effect. The design task does not claim that missing CLOSE caused historical losses, that existing features predict exits, or that counterfactual hindsight exits are learnable. A later market study would require its own fixed protocol, seeds, useful occupied-decision budget, economics and gates.

## Evidence and novelty

Current native Discrete(3) actions choose HOLD/OPEN_LONG/OPEN_SHORT. With one position, occupied choices cannot close or reverse it. v4.5 proposed CLOSE but explicitly did not implement it. The inspected later task lineage preserves entry-only behavior. No executed post-v4 matched PPO CLOSE treatment was located in this scoped search. Historical [v1.1](../version1.1/implement_v1.md) and [v1.4](../version1.4/implement_v1.4.md) documentation describes manual-close semantics in pre-v4 versions; this is not independently verified legacy execution or a matched current-task result. Their simultaneous reward/action changes do not isolate the current question. v71 frozen-forecast continuation/flatten and v17 cap48/no-trailing are relevant negative evidence, but neither is a matched learned CLOSE treatment. [Evidence matrix](evidence_matrix.md).

v175's occupied rows establish that decisions could occur while positions exist, not that an observable profitable close exists. Its early-exit concentration does not identify avoidable losses. Protective exits can happen on the first next candle, before the next decision; the new capability cannot undo such exits. Existing supervised transfer failures and v71's worse continuation economics lower expectations. This proposal is chosen for the ability to ask a new structural question, not a high estimated chance of profit.

## One minimal action-capability contrast

Do not enlarge the action head. Retain Discrete(3). Both arms share exactly the same implementation except one boolean `allow_discretionary_close`, frozen before construction.

Freeze the current research observation contract at **81 float32 fields: 60 market (56 quantitative + four time), 17 native account, four literal-zero risk fields**. Use hardclip, risk_OFF, no daily mask and the current v121 RiskEnv -> v113 FrameEnv -> root economic lineage. Native account direction is already observable. The v176 class alone has77fields and therefore is NOT the observation-parent replacement. Reuse its pinned `_close_position` and `_has_adverse_open_gap` methods in the81-field research class with explicit method-resolution identity checks, keeping v121/v113/root source unchanged. No risk_ON, newfeature, scaledaccount, learnedexitstate or neural architecture change is included.

Preserve normalization specification: first60 market fields only, account21 unscaled, clip_obs5, clip_reward10, gamma.999, epsilon1e-8, training reward normalization/frozen evaluation raw rewards as previously defined. Generated readiness may construct disposable normalizers using generated inputs; it cannot load historical normalizers, models or learned transform arrays. Read-only JSON schema/provenance metadata and source are allowed; all row payloads must be generated. Mechanical tests must establish81-field order and account/time routing, same-schema arm identity, and no-treatment normalization parity. Actual learned fit-transform/model integration remains a future launch prerequisite, not established by this generated scope.

Configured economics are one position, 8%equity margin, leverage3, native SL1.5/TP3 times max(ATR,0.5%price), trailingfreeze48, cooldown48, partialfills0, historicalfunding, zero entryshaping; same spread/slippage and friction1/2 profiles in both arms. Keep native pre-action eligibility precedence occupied/cooldown/capital and exogenous seed/rank/reset-ordinal sampler. Entry eligibility is distinct from management eligibility.

| Pre-action state | Action0 | Action1 | Action2 |
|---|---|---|---|
| Flat, eligible (both arms) | HOLD | OPEN_LONG | OPEN_SHORT |
| Flat, cooldown/capital-blocked (both) | HOLD | Existing blocked behavior | Existing blocked behavior |
| Long, control OFF | Continue | Continue | Continue |
| Long, treatment ON | Continue | Continue | CLOSE_LONG |
| Short, control OFF | Continue | Continue | Continue |
| Short, treatment ON | Continue | CLOSE_SHORT | Continue |

The opposite-direction code is a close request only while occupied; it is not reversal or opening the opposite side. In treatment, two action codes alias continuation and one requests close; in control all three alias continuation while occupied. This action multiplicity and its effect on native entropy/actor gradients are consequences of the capability treatment, not neutralized away or described as a pure optimal-exit effect. No new masking/actor weighting/entropy intervention is permitted. Action semantics depend on observed current direction, already present in native account state.

No action can change SL/TP, increase/decrease quantity, pyramid or close and reopen in the same step. Automatic protective stops and targets remain active. No new risk fields, stop values, cooldown duration, freeze duration or feature transforms. Do not take a fresh architecture or hyperparameter choice along with this capability.

## Timing and literal economics

Use decision-close timing for both arms, preserving the original research task assumption. This is not a claim of executable venue latency. Observation at completed close t has already processed candle t stops and historical funding. A valid treatment CLOSE settles at recorded raw close t with the parent's normal market-exit spread/slippage (non-stop), explicit maker2/taker5bps economics, signed accrued funding and ordinary cash/ledger accounting. No reward bonus/penalty is added; marked-equity log reward remains the unchanged objective.

Insert voluntary settlement inside the native transition: validate action/episode; reset the per-step closed-trade reward list once; capture `equity_before` before any close; select exactly one close-or-existing-entry branch; advance one candle; perform native stops/funding/termination; compute the existing clipped log-equity reward from that captured equity. Do not pre-close in a wrapper then call parent.step, since that resets step-ledger bookkeeping and obscures the reward denominator. Preserve marked-to-liquidation valuation rather than adding realized PnL as an extra reward. Copied step logic must be AST/diff reviewed, with OFF behavior matching the corrected native81-field class for all generated inputs; intentionally allowed source differences are the in-transition capability branch and observational metadata only.

A discretionary close is permitted irrespective of position age. The inherited48-bar setting freezes trailing updates; it is not mandatory holding. The already-completed candle is never reprocessed after the close. The transition then advances to t+1 once, applying native funding/terminal rules to the resulting flat state. Exiting at t cannot be charged funding for exposure at t+1; all earlier funding remains charged exactly once. At insolvency/liquidation/session boundaries use the original priority contract, not a rescue action after an unavailable observation.

CLOSE sets last_exit_step=t and clears that position exactly once. Existing cooldown blocks subsequent entry decisions t through t+47; first possible new entry is t+48, subject to other gates. There is no same-step reentry or reverse trade. At most one close, one exit fee and one ledger entry per closed position. Invalid requests must not incur fees.

Save management metadata separately from the existing entry metadata: pre-action step/direction/age, requested action, allow-close flag, management-eligible, close-requested, close-executed, close-rejection reason, closed trade identifier, and `decision_end_equity` immediately after the action branch. Native `entry_metadata.opened` continues to mean entries only. A discretionary close creates a closed trade but no new entry; never infer new entry execution from a closing action. The old entry predicate `(reason==eligible)&(action!=HOLD)` remains an ENTRY assertion when pre-action entry metadata is retained; it says nothing about valid management actions in occupied states. Preserve that assertion rather than reinterpreting CLOSE as an eligible entry. Lifetime entry/closed counts reconcile with remaining positions and terminal settlement, including original total opened==total closed at fully settled endpoints. The old entry-only evaluator lacks management-action assertions and is not approved for a future market run until its trace/checks are extended and verified for this capability.

Use the reviewed v176 gap correction identically in OFF and ON. Retain ordinary protective SL/TP/raw-open/ATR timing. v174 historical returns/weights are context, NOT matched controls under this changed shared execution contract. A later market comparison would need fresh matched controls or independently demonstrated exact equivalence; it cannot combine old chosen outcomes with newly corrected economics. Do not mutate v176 or any parent source.

## Scope of the next implementation, if separately approved

Only a version-local paired environment adapter and generated mechanical tests. Zero models, policy inference, optimizer steps, market replay, market data/arrays, collector or production integration. Import pinned environment source only. Guard each generated fixture path; preserve original source hashes and report literal action/state/account traces.

Finite implementation verification allocation: at most4096generated environment transitions and512settlement attempts cumulatively, including failing tests and independent review. These are new, explicitly prospective local mechanical limits; v176's closed1792/424debt remains preserved and is not reset. If a limit is reached, preserve partial evidence and return NOT_READY; do not automatically extend. No long training or five-hour cooling period is planned for this bounded generated task. No arbitrary per-model wall timeout is introduced, since no models run. Do not turn review waiting into scientific learning time.

Required hand-checked cases:

1. OFF reproduces the corrected native81-field reference exactly for identical actions/seeds on generated no-gap/true-gap/funding/terminal profiles. Its economic settlement alone also matches the pinned77-field v176 class on equivalent native account paths; do not require mismatched observation vectors to be equal.
2. ON also matches OFF whenever no valid occupied opposite-direction request occurs. Explicitly demonstrate both-direction no-treatment parity, not just aggregate PnL.
3. Long/short voluntary-close cash, quantity, spread, slippage, exit fee, funding and log-equity reward computed independently. Confirm reason=discretionary_close and no stop-only surcharge; distinguish this intentional normal market exit from protective stop costs.
4. Flat opposite action retains native OPEN semantics; occupied opposite closes only in ON. Continuing/blocked actions incur no close fee. No reversal, duplicate close or same-step entry.
5. Pre-action versus reached-candle order, first-candle protective exit, no retroactive rescue, age0/1/47/48/49, reset/truncation/real terminal, historical funding around close, and cooldown t+47/t+48.
6. Perturb future high/low/close/ATR and funding after decision t: the immediate voluntary fill at t must not depend on those future values. Other subsequent outcomes may legitimately differ.
7. Exact81-field observation order, four zero risk fields, market-only normalization and same-schema arm identity; distinct entry/management telemetry and lifetime open/closed/remaining conservation; pre-settlement equity denominator and per-step close-reward history retained. Exact arm/config/schema/source identity in trace metadata; no environment-state treatment flag mutation mid-episode; no change in market-feature normalization or RNG solely from reporting.
8. Independent review verifies changed transition logic, literal accounts, parent/mapped predecessor identity and cumulative usage. Missing review is pending; no automatic policy training after mechanical pass.

## Readiness verdict and stopping rule

A generated PASS means the paired transition capability is implemented consistently. It does not establish learnability or positive expectancy and does not authorize a market study. Any failed timing/accounting/identity test, undefined termination priority, inability to preserve same-code OFF parity, or quota overrun gives NOT_READY and prevents future execution. Resolve code defects within scope and quotas; do not change scientific semantics to make a failing market result pass.

Before any future fitting, specify one endpoint/seed family, fresh matched initialization, native recurrent/normalization reset schedules, useful occupied/entry decision support, controls and a causal positive/null control capable of distinguishing a learned close from always-close/never-close. Define cost-inclusive net/DD/support criteria and failed-result interpretations prospectively. None of those training experiments, budgets or thresholds is selected by this design-only document. If existing information cannot plausibly support a narrow exit-learning question or the contrast cannot isolate the capability package, reject further work without a training sweep.
