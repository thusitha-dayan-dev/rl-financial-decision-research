# Return the work to the existing RL model

User direction, 2026-10-14: the objective is to improve the existing Binance BTCUSDT USDT-M Futures RL model toward demonstrated net profitability. Standalone strategy exploration must not displace that objective. This document corrects scope and queue; it is not a new empirical result or a ready training protocol.

## What the evidence means for this model

- Root config.py still selects v4.11 and train_agent.py constructs RecurrentPPO with CryptoSotaFeatureExtractor. Research adapters and experimental optimizers are separate. A long list of completed research versions does not mean those changes were adopted into the root model.
- Historical reward/data/accounting fixes are already implemented. Scoped reward, GAE, Adam, entropy, action-mask and critic comparisons do not establish a remaining universal arithmetic defect. Do not repeat them without a new discrepancy.
- v4.82 implemented and reviewed an isolated next-open execution adapter with explicit user maker/taker fees; it is reusable existing work, not a new implementation to recreate. Root production still uses same-close semantics and legacy 1/4 bps fees. These known differences require an explicit candidate contract, not a claim of a newly discovered loss cause. Raising fees cannot itself improve net PnL.
- v4.91 supplied-cue PPO policies learned positive synthetic mean returns, but two seeds failed sampled drawdown. Keep that failed gate. v4.94-99 real forecast-transfer recipes failed; those supervised objectives are not identical to the sequential PPO objective.
- v4.105 closes one daily reversal rule. It neither proves the RL model cannot be profitable nor identifies the cause of its losses. A profitable standalone rule or regressor is not a universal prerequisite for investigating a justified RL intervention.

## Selected next work, directly tied to PPO

Prepare ONE bounded observation-state intervention for the existing PPO task, before any fit: whether explicitly providing causal execution-risk state improves value/advantage learning and subsequent entry decisions compared with the inherited observation. This is a candidate hypothesis, not a confirmed remedy or a launch-ready study.

The gap is not newly discovered: v4.6/v4.7 and the 2026-09-29 forensic audit already demonstrate incomplete instantaneous state; trading_env.py _get_obs still exposes direction, capped age, cooldown and PnL but no explicit active stop/target distances or direct execution ATR/price. Those collision demonstrations should not be rerun as new research. The historical standalone ATR payoff probe did not show benefit; inspect its exact scope before asserting novelty. Recurrent memory may infer information. Since actions cannot manage an occupied position, active-stop information may chiefly affect the critic; do not pretend adding state creates a CLOSE action or automatic alpha.

Immediate deliverable: a finite model-linked design/readiness decision that (1) reconciles that earlier ATR probe with current observation and feature-extractor wiring, (2) identifies any genuinely untested state intervention, (3) specifies a causal state-only wrapper reusing the execution adapter, matching observation dimensions in controls where needed, and (4) predeclares a single paired PPO comparison. If earlier evidence already covers the same intervention, record that and do not repeat it. No automatic alternative-strategy search.

A future comparison must hold architecture, action semantics, reward, costs, data membership, endpoint and seed schedule fixed between arms; add only the selected observation information. Preserve an unchanged baseline and pair models with their own normalizers. First verify field timing, prefix invariance, state reset and unchanged execution/reward for identical actions using synthetic fixtures. The existing custom extractor's market/account/time slicing must be checked; appending fields blindly is not an implementation.

Before any fit, record exact fields/scales and flat-state handling, baseline recipe, useful-decision count, budget, seeds, economic/support/risk gates, independent review and source/data fingerprints. Reuse completed controls; no entropy/layer/critic sweep or another arbitrary 2M run. Development market evaluation, if justified and readiness-approved, measures net PnL, drawdown, turnover, fees/funding and decision behavior against the matched baseline and HOLD. Neither synthetic success nor MSE alone suffices. Deterministic and sampled objectives need explicit prospective roles; old risk failures remain failures.

## Outcome sought and boundaries

Desired output: a reproducible trained PPO policy plus matching normalizer/config whose cost-inclusive performance survives chronological development checks and then eligible independent confirmation, before separately authorized paper/live steps. Profit remains empirical; there is no promised success date or probability.

No market payload, model checkpoint, network or process launch occurred in this scope reset. No code behavior changed. Consumed TRAIN/VAL remain development-only; TEST and September stay reserved. Collector stays stopped. No live orders. Applicable long runs retain fixed budgets and five-hour/twenty-minute cooling.

References: [completed evidence synthesis](../version4.100_research_synthesis/evidence_matrix.md), [RL ledger](../version4.92_research_decision/completed_work.md), [execution adapter](../version4.82_execution_adapter/README.md), [synthetic PPO conclusion](../version4.91_entropy_schedule/conclusion.md), [risk-state evidence](../project_audit_20260929/forensic_investigation.md), [closed daily-rule result](../version4.105_daily_reversal/README.md).
