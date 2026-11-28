# Single proposed next task — awaiting user approval

**Task:** Causal execution-risk observation design and prior-probe overlap decision.

**Objective:** Decide whether the existing PPO's missing instantaneous execution-risk state leaves a genuinely untested, narrowly scoped intervention after the completed EMA/budget comparison. This is not proof that state omission causes losses.

**Priority:** High.

**Thinking Level:** High.

**Reason:** Current1M outcomes close this EMA extension with sufficient support but no consistent improvement. v4.106 identified an existing incomplete-state concern; v4.107 explicitly deferred it. v4.16 already tested ATR/price in a different payoff-learning recipe, so novelty and causal relevance must be resolved before proposing another fit. This needs careful comparison of task, observation timing, recurrent architecture routing and economic semantics, not a larger hyperparameter search.

**Training Required:** No.

**Code Changes:** No production or experiment behavior changes; documentation/design only.

**Expected Evidence:** A source-linked overlap matrix and proceed/reject decision. Proceed only if there is an untested mechanism and a specific causal field contract, correct feature routing, one intervention, fixed prospective budget and gates; otherwise reject the candidate without training. Do not repeat historical collision demos or generic reward/optimizer checks. Existing execution adapter is reference material, not an automatic simultaneous intervention.

**Approval:** User approval required before this design task starts. No new market training is authorized by this recommendation.

Sources: [v106 scope and limitations](../version4.106_rl_objective_reset/README.md), [v107 explicit deferral](../version4.107_daily_input_hypothesis/README.md), [v16 prior context result](../version4.16_signal_context/report.md), [current completed readout](conclusion.md), [historical evidence matrix](../version4.100_research_synthesis/evidence_matrix.md).
