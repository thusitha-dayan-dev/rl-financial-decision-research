# Current priority after the apparent-fit diagnostic

Read-only prioritization completed. No policy inference, raw market-data access, training, production changes or new experiment. Saved-artifact extraction only. This supersedes historical next-step prose, not prior findings or gates.

## What the evidence now answers

- [v126](../version4.126_fit_readout_recovery/conclusion.md): all36 fitting-window and36 later streams negative. Underfitting, architecture and weak economic information remain distinct explanations.
- Current [FrameEnv](../version4.113_daily_ema_comparison/core.py) uses1024-transition random-start training episodes versus full-frame evaluation. This is an old acknowledged limitation in [v74](../version4.74_research_plan/rl_audit.md), not a newly discovered bug.
- New [saved-prefix extraction](prefix_evidence.json), with trace/receipt hashes verified:30of36 fitting streams already have negative mark-to-market equity change within their first1024transitions;6positive,0zero. This is posthoc descriptive evidence at fixed prior block starts, not random training episodes or independently settled returns. It weakens failure-only-after1024 as the sufficient explanation. No claim that episode regime cannot matter.
- Pinned trading_env.py has no forced settlement at sampling cutoff: positions remain in terminal state for bootstrap. Data/session termination is different. Slicing1025rows and settling at its end would change the task rather than recreate training. Current source hash is checked against v121pins in verification.json.
- [v77](../version4.77_ppo_learning_gate/README.md): immediate-cue simple recurrent3/3 versus custom1/3. [v78](../version4.78_checkpoint_path/conclusion.md): cue readable but policy mapping weaker; no isolated head/wiring bug.
- [v83](../version4.83_bridge_learning/conclusion.md), [v87](../version4.87_entry_actor/conclusion.md), [v91](../version4.91_entropy_schedule/conclusion.md): simple recurrent economic controls already exist; entry-only actor helped synthetic mean returns but sampled-risk gate remains failed. Trying a simple network generically would repeat work.
- [v96](../version4.96_neural_transfer_readout/README.md): supervised simple/custom models fit but both fail transfer; custom relatively better there. Synthetic architecture ranking is not universal market superiority.
- [v119](../version4.119_ema_memory_recovery/conclusion.md) and [v123](../version4.123_risk_eval_recovery/conclusion.md): longer EMA budget and four risk fields fail registered market gates. Do not repeat either or assume extra steps repair the task. [v68](../version4.68_reward_pipeline/README.md) and [v76](../version4.76_frozen_gradient_completion/README.md) already cover scoped reward/gradient arithmetic; no new integrity issue justifies repeating them.

## Single proposed next task

**Task:** Design one matched current-custom versus simple-recurrent PPO learning-control comparison, with a proceed/reject decision.

**Objective:** Determine whether a distinct, controlled test can separate a current policy-representation learning limitation from difficulty shared by both policies under the same economic task. Map prior immediate-cue and flat economic controls first; if the proposed contrast duplicates those, reject it without fitting.

**Priority:** High, relative to another market fit or reset replay; not a claim that architecture is the primary cause.

**Thinking Level:** High. The work is bounded but requires causal scope, prior-protocol reconciliation and meaningful stopping criteria.

**Reason:** Current poor apparent fit plus synthetic representation differences motivate one matched learning question. Neither adding depth nor assuming the flat baseline succeeds follows. The precise current-objective/current-environment matched contrast has not been established by the reviewed reports.

**Training Required:** No for this design task. Any later positive-control fitting needs separate approval after readiness; no automatic market fit.

**Code Changes:** No. Protocol/design documents only; production and pinned sources untouched.

**Expected Evidence:** One reviewed proceed/reject document with an exact overlap matrix, treatment/control definitions, shared observation and reward/economic contracts, sampler/actor objective/recurrent reset contracts, normalization and budgets; specify known-causal-cue and null/reference validity before interpreting learning. Choose a single representation contrast, disclose parameter-count/initialization differences, fix useful-opportunity as well as transition budgets, and define what each outcome would change. Preserve v91 failure; reject scope that bundles objective or risk-state changes or merely reruns prior controls. No market data or inference needed for this design.

**Approval:** Await explicit approval for this next design task. This prioritization review does not authorize fits or production changes.

## Postponed

Episode-reset replay, larger networks, automatic2M extension, entropy/critic/mask sweeps, new feature collection and protected confirmation. Existing prefix evidence reduces the priority of a reset replay; different actor-objective and economics hypotheses remain unresolved but must not be stacked into this contrast.

## Review and continuity

Independent decision review by next127_review agreed with design-only priority and deferring episode replay. It did not approve a numerical protocol, code or training. Review specifically corrected sampling-cutoff versus session-end settlement and warned that flat economic controls already exist. No required numerical readiness review is claimed complete. All original v126 files remain pinned; current root predecessors preserved in baseline_mapping.json. Collector and heartbeat remain stopped/paused.
