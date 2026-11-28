# Next priority after the completed recurrent-state diagnostic

**Recommendation: prepare one matched simple-versus-custom market PPO comparison protocol, with a mandatory control-reuse and resource feasibility decision. Do not train or implement it yet.** This is a revision of the previous prioritization, not new performance evidence and not a claim that the simple model will be profitable. The requested evidence/source review is complete; the proposed protocol has not received independent review.

## Why revise the previous recommendation?

The previous no-new-experiment decision correctly rejected unmotivated tuning and did not claim the market architecture contrast was already completed. On reconsideration, it gave too little priority to distinguishing **evidence sufficient to adopt a repair** from **evidence sufficient to justify one diagnostic comparison**. Failure of a synthetic promotion gate does not logically answer the unperformed market contrast. Conversely, an unperformed contrast alone is not enough reason to run it.

Here the motivation is specific: the simple front end learned positive means in all six matched synthetic signal streams, while all three custom sampled streams were negative. That is evidence of a learning difference under one matched PPO task, although neither family passed its complete gate. Together with repeated negative custom-market results, this makes a direct market representation contrast more informative than another optimizer variation. Against it, the supervised market comparison favored custom relatively and both representations failed transfer. The expected benefit is resolving a model-selection question, not a high-confidence profit repair. [v132](../version4.132_normalizer_recovery/conclusion.md), [v96](../version4.96_neural_transfer_readout/README.md), [v142](../version4.142_market_entry_readout/report.md).

The new v152 result lowers the priority of the measured recurrent-state mechanism. It does **not** increase the probability that simple will win by elimination, and cannot establish architecture as the primary cause. This recommendation is an explicit reassessment of existing evidence after the user's renewed request, not a claim of newly discovered market alpha. Prior [v143](../version4.143_next_priority_decision/decision.md) and [v152](../version4.152_state_budget_completion/next_decision.md) remain preserved historical decisions.

## What is already answered, and what is genuinely missing?

| Evidence | What it establishes | What it does not establish |
|---|---|---|
| v77/v78 immediate-cue work, reconciled in v128 | Simple passed more seeds; custom cues could be readable despite weak policy mapping. | No identified wiring repair and no matched BTC economic result. |
| v83/v87/v91 simple economic fixture, reconciled in v128 | Simple PPO economic learning and entry-actor interventions were already tested; entropy variants retained risk failures. | A new generic easy-cue or entropy run would not answer the market architecture question. |
| v132 matched economic synthetic architecture comparison | Simple signal net is positive in 6/6 streams; custom sampled net negative in 3/3. Simple exceeds the 1% DD gate in 6/6; relative superiority and both full family gates fail. | No architecture promotion, market superiority or isolated GRN/Time2Vec fault. |
| v96 supervised market transfer | Both recipes fit apparent TRAIN targets but all 18 real neural outer fold/seed skills are negative. Custom is relatively better. | Its fixed 32-frame, direct-net MSE task is not sequential PPO; its simple Linear+Tanh front end is not v132's fixed padding adapter. It cannot substitute for the proposed comparison. |
| v119/v123 market EMA and risk-state interventions | Both failed their registered market gates; final streams were negative. Longer training did not supply a general rescue. | No simple frontend arm was run in either comparison. |
| v126/v127 fitting-chronology and prefix evidence | All 36 fitting-window streams lose; 30/36 fixed 1,024-step prefixes already lose marked equity. | No proof that all economic information is absent or that model capacity alone is responsible. Do not repeat this extraction. |
| v136 custom entry-actor synthetic intervention | Custom can improve known-cue learning; risk failures remain. | No universal inability to learn; no BTC advantage. |
| v142 actor-only market transport | At 1,048,576 steps the actor restriction fails consistent improvement; all 72 unique streams have negative net and actual-executed-price gross. | Both arms use the custom frontend. The result is not a custom-versus-simple contrast. Gross includes execution-price friction. |
| v144/v152 source and recurrent-state work | No new actionable defect in inspected source paths; low recurrent-state output/surrogate sensitivity at six anchors. | Not exhaustive bug freedom, optimizer convergence, or absence of all recurrent effects. |

Primary mapping: [v128 evidence map](../version4.128_matched_ppo_design/evidence_mapping.md), [v132](../version4.132_normalizer_recovery/conclusion.md), [v96](../version4.96_neural_transfer_readout/README.md), [v119](../version4.119_ema_memory_recovery/conclusion.md), [v123](../version4.123_risk_eval_recovery/conclusion.md), [v126](../version4.126_fit_readout_recovery/conclusion.md), [v127](../version4.127_next_learning_decision/decision.md), [v136](../version4.136_entry_transport_execution/report.md), [v142](../version4.142_market_entry_readout/report.md), [v144](../version4.144_source_boundary_review/report.md), [v152](../version4.152_state_budget_completion/report.md). These are scoped reviewed findings, not newly recomputed numerical studies.

## Ranked alternatives

1. **Highest value if continuing the original PPO investigation: design the direct market frontend comparison.** It tests an existing, technically defined alternative with relevant learning evidence. The decision is whether replacing this frontend merits further consideration under the same market task. Approval is for design only; an unfavorable feasibility review must end the proposal.
2. **Economic information/task reformulation remains the larger unresolved issue.** Existing native-exit, cost, target, horizon, history, volume/funding, calibration and neural-transfer studies already cover many obvious suggestions. No specific new feature or economic mechanism is established here. Do not relabel a broad strategy search as a model bug fix. [v100 matrix](../version4.100_research_synthesis/evidence_matrix.md), [v106 scope](../version4.106_rl_objective_reset/README.md).
3. **Decision-time/SMDP, exit controls and critic alternatives remain deferred.** They could change the problem substantially; failed actor masking and sparse eligibility do not prove they are the needed correction. The current review found no new discriminator warranting them ahead of the direct representation benchmark.
4. **Do not repeat reward arithmetic, entropy/critic/depth sweeps, EMA/risk bundles, burn-in, generic source audits or automatic 2M runs.** Those exact branches have scoped evidence; changed hypotheses or concrete discrepancies are required.
5. **Protected confirmation and deployment remain ineligible.** No candidate has passed the current development economic requirements. The stopped collector stays stopped.

Stopping research now remains reasonable if the user does not value this remaining bounded comparison enough to fund it. There is no scientifically mandatory test that guarantees a profitable result.

## Concrete scope of the proposed design task

The question is: **with the same market task and ordinary PPO objective, does replacing only the custom frontend with the already defined information-preserving simple frontend improve economic behavior consistently enough to justify considering that replacement?**

Use v137/v141 ordinary-control semantics as the starting contract: 81 observations (60 market, 17 native account, four zero risk slots), hard-clipped transform, native market execution/exit/funding/reward and random 1,024-step training episodes. Keep its recurrent/head geometry, PPO settings, normalization algorithm, data memberships and evaluation contract fixed. Do not silently import the synthetic next-open clock, 256-step episodes, known cue, or entry-only actor objective. This remains a research counterpart of the original PPO, not identical to every old 77-input production run. [v137 protocol](../version4.137_market_entry_design/protocol.md).

The candidate frontend already exists: v129 `Padding` maps 81 inputs to 128 by appending 47 zeros, retaining the actor and critic LSTMs at 128. It is not a newly invented deep network or stock flattening that silently changes LSTM input geometry. Analytic counts are 488,676 custom versus 330,756 simple parameters. Frontend gating, Time2Vec, LayerNorm, dropout, scaling and parameter count differ as a package; even a positive comparison cannot isolate one component. [v128 protocol](../version4.128_matched_ppo_design/protocol.md), [source](../version4.129_matched_ppo_readiness/core.py).

A defensible starting budget for the design is three seeds, 42/43/44, at the existing 1,048,576-step market endpoint and 64 updates, not a new short 262k pilot. This is a prospective design anchor, **not a registered or authorized run** and not proof of convergence or adequate statistical power. Keep the prior 4,096 eligible-transition and 30-trade engineering support floors unless the design explicitly identifies a prospective reason otherwise; no extra steps to manufacture support. Carry forward separate paired-improvement and absolute cost/risk gates, both evaluation modes and fixed blocks; no best seed/checkpoint selection. The design must compute numerical fit/evaluation/repeat/verification/storage/time budgets before any readiness implementation.

### Existing-control reuse is unresolved, not a promise of cheap execution

The three v141 ordinary-control initial/final pairs and saved outcomes exist. The current review read initial metadata only; it did not deserialize policies. Source inspection reveals a real matching issue: v129 synthetic code separates collection/optimization RNG and copies common backbone tensors from a template, whereas v141 uses native initialization/global RNG. Copying the whole synthetic runner into the simple market arm would therefore change more than the frontend. [v129 core](../version4.129_matched_ppo_readiness/core.py), [market model](../version4.138_market_entry_readiness/model.py), [market runner](../version4.141_market_timeout_recovery/runner.py), [pair contract](../version4.141_market_timeout_recovery/pairs.py).

The approved design should first determine whether the retained custom controls can serve as valid fixed comparators, with exact source/runtime/data/economic identities and a defensible prospective simple initialization/RNG/reset contract. Reuse requires a written demonstration; same seed or available checkpoints alone is insufficient. Architecture-induced later actions, recurrent states, eligibility, reward normalization and RNG consumption can diverge and must be reported rather than falsely forced equal. If the only valid design requires freshly matched controls, state why, quantify the cost of all six fits, and request that distinct launch allocation later. Do not automatically refit controls or count historical runs as matched after changing their contract.

### What each eventual outcome would change

| Outcome | Permitted conclusion / action |
|---|---|
| Invalid matching, resource infeasibility, incomplete run or insufficient support | Reject design/launch or mark the completed comparison inconclusive as applicable. No empirical rejection of an architecture; no automatic retry/extension. |
| Simple improves consistently but still fails absolute economic/risk gates | Frontend sensitivity is supported in the tested task, but no profitable candidate. Do not promote it or automatically start a repair sweep. |
| Simple passes both prospective relative and absolute development gates | An exploratory replacement candidate merits separately approved confirmation design. Reused development outcomes are not independent confirmation or live authorization. |
| Simple is no better, both lose, or gains are inconsistent across seeds | Close this exact frontend comparison and stop automatic frontend/optimizer iteration on this recipe. This does not prove all market information or all RL algorithms unprofitable. |

The independently reviewed protocol must make these decisions numerical before implementation. It should reject a proposal that cannot change an adoption decision, bundles treatments or merely repeats synthetic/supervised tests. No protocol, code or training approval is implied by this prioritization report.

## Method and verification limits

Read-only source/report review and metadata/hash checks were performed. The 246-entry v152 closure manifest verified before preserving root bytes. Its reviewed numerical result and closed budgets remain intact. Current initial control metadata records all three ordinary-control seeds at step zero. No training, model deserialization, policy inference, simulator replay, raw market payload access or production change occurred. Prior result reviews remain complete within their scopes; this priority recommendation is primary-agent analysis, **not independently reviewed protocol approval**.

Three primary abstracts were consulted for methodological context: [Andrychowicz et al.](https://arxiv.org/abs/2006.05990) on implementation-choice effects in a common on-policy framework; [Henderson et al.](https://arxiv.org/abs/1709.06560) on variability and standardized baseline comparison; [Colas et al.](https://arxiv.org/abs/1806.08295) on seeds and statistical power. None selects this architecture for BTC or proves that three seeds are sufficient. The project-specific recommendation above is an inference from local evidence. Full paper reproduction was not performed.

Exact references and review scope are recorded in [source_inventory.json](source_inventory.json), [authorization_scope.json](authorization_scope.json), [external_sources.json](external_sources.json) and [progress.md](progress.md). The next task requires explicit approval as specified in [next_decision.md](next_decision.md).
