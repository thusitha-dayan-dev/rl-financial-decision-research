# Completed-work ledger

Updated 2026-10-13. This ledger records dispositions, not a queue of experiments to repeat. Current action: [next-study decision](next_study.md). Older “next” text is historical unless explicitly carried into that decision.

## Earlier market, data and optimizer work

These groups summarize the existing [RL audit](../version4.74_research_plan/rl_audit.md), [data audit](../version4.74_research_plan/data_audit.md), and [evidence audit](../version4.74_research_plan/evidence_audit.md). Numeric results were not rerun here.

| Work | Disposition and remaining limit |
|---|---|
| v4.6–v4.11 execution, settlement, normalization, episode, Futures/funding fixes | Historical fixes are implemented; do not describe them as current unfixed defects. Simulator/live assumptions remain separate. |
| v4.11 full market PPO | Did not establish profitability. Reviewed 2M snapshot: -17.45% with costs versus +6.16% without execution friction, funding retained. Different trajectories prevent simple additive cost attribution. |
| v4.12 entropy, v4.13 action mask, v4.14 critic weight | Completed negative/mixed comparisons; no promoted remedy. Masking mechanically worked but did not create profitable selectivity. |
| v4.15–v4.29 targets, features, costs, exits, thresholds and sampling | Multiple failed or fragile screens; costs matter but are not demonstrated to be the sole cause. Stride aliasing was corrected, not left open. |
| v4.30 and later funding leads | Interesting development candidates, but support, concentration and state-continuation limits prevented a profitability claim. Reserved September outcomes remain reserved. |
| v4.42–v4.60 aligned targets, L2, funding prediction and transfer | No robust promoted candidate. Tiny L2 sample limits conclusions; neither proof that L2 is useless nor a reason to restart collection by default. |
| v4.65–v4.73 calibration, uncertainty, position state and direct-net fit | Fragile apparent positives did not establish stable chronological economic transfer. v4.73 trees fit training targets but later skill was negative. Matched neural comparison remains open. |
| v4.68 reward-to-PPO integration | Scoped normalization, GAE, gradients, Adam and replay checks completed; no new defect in covered paths. Not proof of learning stability or market edge. |

## Recovery and synthetic learning studies

| Version and evidence | Completed result | Consequence |
|---|---|---|
| [4.74 plan](../version4.74_research_plan/README.md) | Consolidated evidence and staged recovery plan | Historical foundation; current ordering is revised explicitly in v4.92. |
| [4.75 access/reviews](../version4.75_research_access/review_closure.md) | R1–R5 scoped review receipts complete; development access registry and evaluator guard implemented | No generic outstanding review debt. Guard is not an OS sandbox over every legacy script. |
| [4.76 clone comparison](../version4.76_frozen_gradient_completion/README.md) | Original 144 discarded Adam comparisons completed | No selected clipping/critic repair. Do not rerun the previously missing experiment as if pending. |
| [4.77 immediate cue](../version4.77_ppo_learning_gate/README.md) | Flat 3/3 pass, custom 1/3 pass; null valid | Old recovery Tasks 1–3 completed; learning evidence is architecture-dependent. |
| [4.78 frozen path](../version4.78_checkpoint_path/conclusion.md) | Cue representation remains readable in failed custom policies; policy mapping weaker | No simple last-layer/wiring repair identified. |
| [4.79 economic control](../version4.79_economic_control/README.md) | All three sparse/delayed signal gates fail; null valid | Immediate cue success does not imply economic learning success. |
| [4.80 entry clock](../version4.80_entry_clock/README.md) | All three synthetic signal gates pass with known phase-0 eligibility | Same three actions suffice for this fixture; synthetic clock is not a BTC feature. |
| [4.81 timing](../version4.81_production_timing/README.md) | 16 generated cases / 116 transitions mapped | No new reward arithmetic defect on covered paths; execution/state deployment gaps explicit. |
| [4.82 adapter](../version4.82_execution_adapter/README.md) | Isolated next-open execution adapter implemented and checked | Adapter implementation is completed, not next work; not production integration. |
| [4.83 bridge learning](../version4.83_bridge_learning/README.md) | All three full signal gates fail; null valid | Production-shaped synthetic learning unresolved. |
| [4.84 decisions](../version4.84_bridge_decisions/conclusion.md) | Diffuse probabilities, sampled losses and some argmax misses | Frozen diagnostic complete. |
| [4.85 entropy zero](../version4.85_bridge_entropy/conclusion.md) | All three full gates fail under full actor loss | Entropy removal alone insufficient. |
| [4.86 entry updates](../version4.86_entry_updates/conclusion.md) | Entry advantage signs useful; blocked-step actor gradients often substantial | Motivated one actor-loss comparison; not universal proof of harmful interference. |
| [4.87 entry actor](../version4.87_entry_actor/conclusion.md) | All signal returns positive in both modes; seed 42 full pass, 43/44 sampled drawdown fail | Promising synthetic intervention, not an approved market candidate. |
| [4.88 drawdown](../version4.88_drawdown_attribution/conclusion.md) | Failed seeds' original sampled worst-path losses largely false entries during NONE cues; seed 42 also includes unrealized drawdown on a later-winning correct trade | Scoped attribution complete; cannot inherit it for later runs without replay. |
| [4.89 probabilities](../version4.89_original_probabilities/conclusion.md) | Most false NONE entries had HOLD argmax but diffuse probabilities | Does not establish entropy as unique cause or counterfactual deterministic PnL. |
| [4.90 entry entropy zero](../version4.90_entry_entropy/conclusion.md) | All three full gates fail, including seed-42 all-HOLD deterministic result | Rejected as remedy. |
| [4.91 fixed schedule](../version4.91_entropy_schedule/conclusion.md) | Six exact 65,536-step fits verified; signals positive; full gate 1/3, null valid | Entropy branch closed. No full training or promotion. |
| [4.92 decision](README.md) | Current documentation consolidated and one next design task selected | No new fits; readiness remains NOT READY. |

## Open questions, not automatic jobs

1. Matched neural training fit versus chronological development transfer: selected next protocol task.
2. Production-shaped PPO sampled-risk reliability: still unresolved; all failed gates retained.
3. Historical transfer of entry-only actor loss: untested in the reviewed scope; conditional later study, not scheduled alongside the neural diagnostic.
4. Deployable observation/execution contract and independent economic confirmation: required before promotion. Neither old validation nor synthetic performance is independent confirmation.

Reopen a closed branch only with a specific changed hypothesis/input or an identified integrity defect. Record why existing evidence does not answer it and fix a budget before any run.
