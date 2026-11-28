# User clarification — 2026-10-24

The user explicitly clarified that the TP/SL, cooldown and minimum-hold questions were not a request to hurry, interrupt the current comparison, or prioritize those hypotheses automatically. After the approved frontend comparison finishes and its results are independently reviewed, assess the evidence and remaining uncertainties before choosing the next research direction.

Preserve these distinctions in that assessment:

- TP/SL: entry distances use fixed multipliers of an ATR-based distance with a price floor, not a fixed dollar distance. v17 tested frozen-signal exit variants; it did not establish the effect of retraining PPO under changed TP/SL rules.
- Cooldown: behavior and sparse entry eligibility have been measured. v142 tested an entry-eligible actor-loss intervention, not a shorter-cooldown retraining comparison. Sparse eligibility is policy/position/cooldown dependent; it is not proof that cooldown causes the losses.
- Minimum hold: v81 verified that the configured 48 steps freeze trailing updates rather than prohibit early protective SL/TP exits or force an exit at 48. The economic/learning effect of changing that freeze remains a distinct question.

These are relevant unresolved hypotheses, not proven primary causes, completed causal tests, or an automatically selected next experiment. Check the existing evidence and scope before proposing any repeat. Use saved artifacts first where they can answer the question; choose a new narrowly scoped task only if it would resolve a decision-relevant uncertainty.

References: [v17](../version4.17_cost_exit_audit/report.md), [v81](../version4.81_production_timing/README.md), [v142](../version4.142_market_entry_readout/report.md), [current scientific protocol](../version4.154_market_frontend_design/protocol.md).

This note changes no scientific protocol, pinned source, training configuration, budget, approval boundary or scheduled check. It makes no new runtime-status claim and authorizes no follow-up training.
