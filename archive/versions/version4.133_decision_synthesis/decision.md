# Decision synthesis: REJECT a further synthetic decision/risk intervention now

Scope: the user approved the design-only task proposed by v132. This decision spends no additional training, inference or replay budget. It closes that task; it is not a rejection of the profitability objective or proof that every possible intervention would fail. Independent review is recorded separately in review.md/json.

## Assessment

The matched representation comparison was a useful new question and is complete. Its fixed classification remains **SHARED_OR_MIXED_LEARNING_DIFFICULTY**. Simple earns positive net, adequate rule capture and trade support in all six signal streams, but exceeds the 1% drawdown limit in all six. Custom has three negative sampled streams and one all-HOLD deterministic seed. Neither full family gate passes; relative superiority also fails. Calling this universal inability to learn, or adopting simple as a proven repair, would overstate the result. [v132 conclusion](../version4.132_normalizer_recovery/conclusion.md), [independent review](../version4.132_normalizer_recovery/final_review.md).

The original BTC failure still has no single established primary cause. The remaining distinction is between learning the supplied synthetic cue reliably and finding an executable, generalizing market edge. Fixing the first is not evidence of the second. Earlier supervised transfer could fit TRAIN but all 18 outer fold/seed forecast-skill comparisons were negative relative to the fixed fit-mean reference; original PPO market probes were negative in fitting chronology as well as later windows. [v96 ledger](../version4.96_neural_transfer_readout/completed_work.md), [v126 conclusion](../version4.126_fit_readout_recovery/conclusion.md).

## Evidence and overlap map

| Question | Existing answer and scope | Remaining uncertainty; implication |
|---|---|---|
| Is the cue inaccessible to the custom network? | v78 frozen readouts recover cues better than its actual action head; supervised readouts receive labels PPO does not. | Readability is not a head bug or causal repair. Do not repeat generic readout/head/layer work. [v78](../version4.78_checkpoint_path/conclusion.md) |
| Is entry credit absent or sign-reversed? | v86 small fresh-rollout audit finds positive correct-action and negative incorrect-action advantages; nonentry gradients often larger, not uniformly antagonistic. | Local frozen/discarded updates do not establish sequential training convergence or current v132 gradients. No universal reward/credit failure established. [v86](../version4.86_entry_updates/conclusion.md) |
| Does suppressing nonentry actor surrogate help? | Matched v87 intervention improves signal mean returns at its 65,536-transition fixture budget; only one of three seeds passes full gate. | Causal evidence for that intervention in that recipe, not a matched v132 or BTC effect. It is already tested, not a newly discovered solution. [v87](../version4.87_entry_actor/conclusion.md) |
| Why did the earlier sampled risk gate fail? | v88 traces show losses on NONE opportunities in failed worst episodes; v89 shows 85/88 NONE entries occurred despite HOLD argmax. | Probability breadth and abstention matter there; this is not proof of every v132 worst-DD cause. Do not relabel aggregate trade losses as drawdown attribution. [v88](../version4.88_drawdown_attribution/conclusion.md), [v89](../version4.89_original_probabilities/conclusion.md) |
| Does entropy removal or decay repair it? | v90 constant zero fails all three seeds; v91 decay still passes only one of three. The tested entropy branch was closed. | No universally optimal coefficient established. Repeating coefficients/schedules without a new mechanism is not selected. [v90](../version4.90_entry_entropy/conclusion.md), [v91](../version4.91_entropy_schedule/conclusion.md) |
| Does visible risk state repair original market PPO? | v123 matched four-field ON/OFF 1M comparison: NO_CONSISTENT_IMPROVEMENT, all 72 final streams negative. | Does not reject all possible risk information; rejects promoting those fields as the demonstrated remedy. [v123](../version4.123_risk_eval_recovery/conclusion.md) |
| Is this simply short training / held-out generalization failure? | v126 all 36 tested fitting-chronology and 36 later streams negative; v123 longer-budget response mixed. | Evaluation is not an exact random training-rollout replay. Neither pure underfitting nor absent information is proven; another arbitrary 2M run is not selected. [v126](../version4.126_fit_readout_recovery/conclusion.md), [v123](../version4.123_risk_eval_recovery/conclusion.md) |
| What did v132 add? | Common observation/recurrent geometry and PPO recipe representation contrast, with valid null/reference controls. Simple learns positive economic cue behavior; custom sampled behavior is weaker. | Neither passes risk; no architecture-only rescue or BTC root-cause attribution. Old v87/v91 are supporting context, not matched controls. [v128 mapping](../version4.128_matched_ppo_design/evidence_mapping.md), [v132](../version4.132_normalizer_recovery/conclusion.md) |

## Ranked unresolved issues

1. **Market economic learnability and generalization.** Highest relevance to the actual profitability objective; negative v96/v126 evidence is not proof that all market features or strategies lack edge. Existing evidence does not identify a new single treatment that would resolve this by another synthetic run.
2. **Reliable action selection, abstention and risk under the current PPO recipe.** Strong synthetic evidence of a remaining weakness, but not proof it dominates original BTC losses. Ordinary PPO return optimization and the study's maximum-DD acceptance criterion are different objects; their difference alone does not identify the repair.
3. **Entry credit/sampling transport to the current recipe.** The v87 result is real and narrow. Repeating it under current geometry could answer transport, but cannot by itself establish original-market causality or solve its prior risk failure.
4. **Seed sensitivity / finite-budget convergence.** Custom variability is observed. Three seeds and one finite endpoint do not establish asymptotic capacity or the benefit of greater depth/steps. No new sweep is justified by uncertainty alone.

These are priorities of unresolved questions, not an authorized queue of experiments.

## Candidate comparison and rejection rationale

**A. Repeat probability attribution or entropy tuning — REJECT.** Earlier v88/v89 answer the earlier trace question, v90/v91 cover removal/decay, and v132 already has saved entry grouping. A new v132 exact worst-DD decomposition would be genuinely different saved evidence, but its result would not currently choose a validated intervention: both NONE and direction/probability weaknesses are already visible. Do not pay for another replay merely to redescribe them.

**B. Transfer entry-only actor loss to the v132 recipe — NOT SELECTED.** This is not scientifically identical to v87: it could isolate transport to the longer/current recipe with all else fixed. The reason to defer is value, not a false claim of redundancy. Prior intervention improved means but retained risk failures; new simple ordinary-PPO results already show positive cue learning without passing risk. Another synthetic transport contrast would still leave the principal market-edge uncertainty unresolved. No evidence currently selects it over other credit mechanisms. A full protocol/budget is therefore not manufactured here.

**C. Add drawdown penalties, decision-time transitions or probability thresholds — NOT SELECTED.** These are potentially distinct hypotheses, not completed experiments claimed to fail. Drawdown penalties alter the objective and require prospective coefficient/history semantics; decision-time transitions alter credit horizon, reward aggregation and discounting; action thresholds alter execution/support. No current artifact identifies one as the isolated repair. Lowering exposure or loosening the DD gate can also change risk mechanically without demonstrating better learning. No architecture replacement, threshold search, reward shaping or bundled intervention follows.

The single decision is **REJECT launching or implementing a new synthetic decision/risk-objective experiment on the present evidence**. This is a resource-priority judgment with explicit uncertainty, not statistical proof of futility. The authorized design task can finish without inventing a runnable test.

## Deterministic versus sampled use

Existing evaluation code uses deterministic actions by default: [evaluate.py](../../evaluate.py) (`run_backtest`, line 85; main call, line 426) and [trading_evaluator.py](../../trading_evaluator.py) (lines 183/186). That establishes existing evaluation behavior, not an approved live deployment policy. No live deployment is authorized.

Deterministic returns test argmax behavior; sampled returns test the learned action distribution and are a required part of the registered v128 learning gate. They are not interchangeable performance estimates, and one sampled path per stream does not estimate the whole stochastic return distribution. Retaining sampled mode is required for this completed study regardless of future deployment preference. Even dropping it would leave all three simple deterministic streams failing DD. A future deployment-specific contract must be prospective and cannot reclassify these results.

## Concrete alternative and reopening conditions

Stop spending compute on this branch now; retain the current model as an unsuccessful research candidate, not a model ready for trading. No command is required from the user. Keep completed artifacts available and preserve all negative gates. This avoids another design-to-design loop: no automatic successor task or additional design task is queued.

Reopen only when a **specific decision-changing reason** is supplied: for example an independently reproducible integrity defect, an independently motivated market/economic hypothesis not answered by the consumed development studies, or an explicitly chosen prospective strategy/deployment objective that changes the relevant research question. A new proposal must identify the exact existing comparison it does not duplicate, one treatment, the result that would change the decision, budget/support and failure criteria before approval. Choosing deterministic deployment alone is insufficient to reopen or pass the present failed DD gate. Mere elapsed time, more layers, more steps, or wanting a positive result is insufficient.

This is not a request to collect more data, access reserved TEST/September, repeat market evaluation or silently stop the user's overall profitability objective. It is the outcome of the expressly approved reject-if-no-new-discriminating-question task. Any future implementation/training needs its own explicit approval and appropriate Medium/High/Extra High recommendation.
