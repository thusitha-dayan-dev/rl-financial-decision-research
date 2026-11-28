# v4.92 — research decision and documentation repair

Date: 2026-10-13 (Asia/Colombo). Documentation and evidence review only; no fits, model inference, market-row access, or production-code changes.

The objective remains a rigorously assessed, potentially profitable BTCUSDT USDT-M Futures RL model. Profitability is unresolved. This decision replaces the obsolete next-step instructions in the mutable root documentation; it does not rewrite historical protocols or convert failures to passes.

## Decision

Close the entropy branch. Prepare **one matched neural apparent-fit versus chronological-development comparison** as the next design task. This asks whether neural models can fit the current market target and retain predictive skill later. It does not ask whether another entropy coefficient improves synthetic action sampling.

This is an explicit prospective revision to the ordering in [v4.74](../version4.74_research_plan/README.md): prepare a separate supervised representation/generalization diagnostic while the production-shaped PPO learning gate remains failed. Such a diagnostic may investigate an independent question; it cannot satisfy or waive that PPO gate. The old plan's Tasks 1–3 are completed within scope; its later milestones are conditional, not all completed.

**Readiness: NOT READY TO FIT.** The next action is to write and independently review the bounded study protocol specified in [next_study.md](next_study.md). No training command is prepared by this decision. Historical market entry-only actor-loss training remains a later conditional possibility, not a second concurrent next task.

## Why this route

- [v4.74's RL audit](../version4.74_research_plan/rl_audit.md) explicitly identifies the missing matched neural fit/generalization comparison. The [v4.73 tree study](../version4.73_fit_generalization/README.md) found apparent fit without adequate later skill; it cannot settle the neural representation question.
- [v4.77](../version4.77_ppo_learning_gate/README.md) and [v4.78](../version4.78_checkpoint_path/conclusion.md) distinguish learnable cues from policy mapping problems. They are synthetic controls, not a matched market neural transfer comparison.
- [v4.87](../version4.87_entry_actor/conclusion.md) made all three synthetic signal seeds profitable in both evaluation modes, but two failed sampled drawdown. [v4.90](../version4.90_entry_entropy/conclusion.md) and [v4.91](../version4.91_entropy_schedule/conclusion.md) do not establish an entropy repair. All three v4.91 deterministic components pass, but the registered dual-mode gate still fails for seeds 43/44. It is inappropriate to waive that gate because the existing evaluator defaults to deterministic actions.
- Starting historical PPO now would mix weak market predictive evidence, execution/state contract gaps, and policy-learning changes. A bounded representation study separates one of those questions first. More layers and another full 2M run are not justified by the current evidence.

## What was corrected here

The previous root files appended new summaries above stale instructions describing completed studies as upcoming work. Their exact bytes are preserved in [baseline README](baseline/README.md) and [baseline status](baseline/research_status.md). Current entry points now have one next action, a linked [completed-work ledger](completed_work.md), and durable [project instructions](../../AGENTS.md).

All 123 file hashes in the v4.91 report manifest matched before editing; see [parent receipt](parent_integrity.json). Earlier reports, pinned sources, artifacts and protocols remain unchanged. Future parent verification must map the two mutable root paths to these preserved baseline bytes, rather than treating legitimate documentation updates as artifact corruption.

## Scope and review

Historical conclusions are reviewed evidence, not numerical experiments repeated in this version. Earlier work is grouped from v4.74's audits; recent v4.75–v4.91 conclusions and review receipts were examined directly. This is not an exhaustive fresh validation of every old code path or raw artifact. Independent recommendation/draft review is recorded in [review.md](review.md); final documentation integrity is recorded in [verification.json](verification.json).
