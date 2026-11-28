# v177 research-direction review

Status: **COMPLETE: source/saved-report review and design independently accepted with no blocking findings.** [Final review](final_review/review.json). The pass authorizes no implementation, training, market or production execution; it supports the next separately approved generated-only task. Reviewed draft bytes are preserved in [publication mapping](publication/baseline_mapping.json). No market/model payload, replay, inference, training or production edit.

## Decision

Reject immediate new training and generic repeated entry/null/payoff diagnostics. Select **only a bounded isolated implementation feasibility step for optional occupied-position CLOSE**. Independent design review passed; separate implementation approval remains required. It keeps the existing model's entry task and proposes one additional state-dependent capability without enlarging the action head. [Contract](protocol.md).

This is a new structural task question within the inspected current lineage, not a confirmed loss cause or a profitable recipe. The decision to design it is not stronger evidence than the many negative results. It can fail at the design/readiness stage; no market run follows automatically.

## Why not repeat the apparent obvious tests?

The source review found direct predecessors often omitted in later summaries: v11 already compared frozen PPO random directions and588 matched-time LONG/SHORT candidates; v12 used1045 common training anchors; v15 generated native two-sided outcomes; v46 examined hindsight opportunity; v55/v66/v67 tested timing/direction/subset controls. Those reports answer different scoped contracts, but prove these generic questions were not simply missed. A new checkpoint population alone is insufficient reason to repeat them with no decision consequence. [Evidence and limits](evidence_matrix.md).

Current saved traces cannot supply exact native opposite-direction outcomes. Old fixed-horizon labels share some timestamps but disagree on execution timing, costs, barriers, sizing and endpoint. Joining them, negating a long trade, or treating probabilities as predicted PnL would produce an invalid shortcut. No such computation was run.

## Why consider CLOSE design?

Current source only permits entering positions; an occupied opposite-direction request cannot close/reverse one. The policy has no discretion to act on post-entry information before automatic exits. A capability contrast asks about that missing control, whereas v123 changed observations and v142 changed actor support within the same entry-only task. v174 changed frontend packages. None of those treats occupied-position control.

However, historical [v1.1](../version1.1/implement_v1.md) and [v1.4](../version1.4/implement_v1.4.md) documents describe manual-close semantics in pre-v4 versions; that is not newly verified legacy execution. v4.5 explicitly proposed but did not implement a matched CLOSE comparison. The scoped current report/source search located no executed post-v4 matched learned-CLOSE study; absence of a found artifact is not exhaustive proof it never occurred. v71 continuation/flatten is a failed frozen-forecast rule, not a matched PPO exit treatment. [Legacy reset](../version4.0/changelog.md), [v4.5 proposal](../version4.5/development_plan.md), [v4.5 exclusion](../version4.5/changelog.md), [v71](../version4.71_position_state/protocol.md).

v175's78.32%exit-through-age48 statistic is NOT evidence that these exits were preventable or that a profitable close was observable. First-next-candle stop losses can occur before any new decision. CLOSE can cut future winners, realize costs earlier, alter cooldown/reentry and amplify churning. Current features may not contain useful exit information. Existing forecast-transfer failures remain opposing evidence. No TP/SL/freeze/cooldown value is selected.

## Proposed isolation

Reuse the same three logits: in ON, an occupied request in the opposite direction means close; in OFF it remains continue. Flat behavior is unchanged in both. Both arms keep the current81-field hardclip/riskOFF observations, market-only normalization, all-valid PPO objectives, fees/funding, automatic barriers and cooling/boundary semantics. The77-field v176 class supplies only its pinned corrected settlement methods to the current research lineage; it is not a substitute observation parent. Voluntary settlement is inserted inside native step after capturing pre-action equity, with distinct entry/management telemetry and preserved reward bookkeeping. There is no new mask, risk feature or entropy setting. State-dependent action multiplicity and downstream trajectories are part of the capability package and prevent claiming a pure exit-quality effect. All future arms must share the v176 correction; old v174 economic results cannot serve as matched controls under that altered shared contract.

The next mechanical scope is zero-fit/generated-only and bounded4096transitions/512settlements including failures/review. A pass supplies an isolated paired transition artifact, not a fitted policy. A later learning or market proposal would still need a specific positive/null control and full prospective numerical learning/economic protocol; that is not silently queued here.

## Priority assessment

1. **High research decision value:** isolate whether occupied-position control is a coherent, genuinely different task before spending on further learning. High thinking is appropriate for timing/causal/action semantics, not because success is likely.
2. **Postpone:** further entropy/critic/layers/EMA/risk/recurrent-state repeats, generic2Mextensions, simple direction/opportunity replays, new collection and production adoption.
3. **Retain scoped correctness:** v176 is complete; the latent generic recurrent-subclass evaluator issue and reporting inconsistencies in v156 are known but do not explain dedicated v174 results. Fix them before relevant reuse, not as a claimed profit remedy.

The current entry-only recipe has no qualified profitable candidate. This is evidence against promoting that recipe, not proof that all RL trading or the project objective is impossible. v174 and all earlier negative gates remain unchanged.

The first final design reviewer was interrupted by a usage limit before saving a verdict. That original interrupted attempt remains without a verdict; its frozen input is preserved in design_history/round0. The retried independent reviewer completed a new passed receipt for the amended design. Source inspection then clarified the exact81-field lineage, in-transition reward denominator, per-step ledger handling and management telemetry. The amended design received that completed review before publication. No implementation was run.

## Closure evidence

Final independent review verified52 current source/report inputs,45 preserved original inputs and74 mapped v176 publication entries. The primary agent rechecked the receipt and evidence identities before status publication. This task performed zero environment transitions, settlements, model loads, policy inference, optimizer updates or market replays. No empirical result was recomputed. [Completion](completion.json). Prior scientific classifications remain unchanged.
