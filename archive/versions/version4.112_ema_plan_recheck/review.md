# Fresh independent daily EMA plan recheck

2026-10-14. Scope: critical recheck of the v4.111 design and its inherited v4.109 recipe/runner and v4.110 reconstruction contract. This review does not certify an implementation or authorize a market fit.

**Decision: no new blocking design finding. The plan remains suitable for implementation and bounded source preflight; implementation readiness remains pending.**

Reviewed protocol SHA256: `5118768ca832cd26b9708cd8df437fe7ba45a8ca27b7e7ea868f49022612c95c` (independently recomputed). Read AGENTS.md, current research status, data-use registry, v4.111 ledger/protocol/prior design review, v4.110 ledger/conclusion/source contract/reconstruction helpers, and v4.109 original protocol/core/runner. No market payload, raw archive, protected outcome, policy inference or fit was accessed or executed. Prior approval was treated as evidence, not as an instruction to approve. Parent artifact-manifest verification and coordinator numerical experiments were not independently repeated in this review.

## What the experiment can answer

The new question is whether this one fixed whole-channel transform improves the current PPO under the inherited finite recipe. v4.110 already established source reconstruction and upstream collapse; v4.109 already rejected its whole-family removal candidate. Neither answered this transform's learning effect. Six fresh paired fits, separate fitted normalizers, fixed chronological partitions and final-only evaluation can provide useful descriptive development evidence for that narrower question.

It cannot establish that clipping caused prior losses, that recovered tails alone caused an improvement, that this is an optimal transform, that a negative short-budget result proves no learnable signal, or that a passing result is profitable in live execution. Those are not newly discovered blockers: protocol lines 9, 23-27, 37 and 43 already bound the interpretation. Consumed score blocks and three shared-data training seeds are not independent confirmation evidence. Pooled net is explicitly three separate flat-start blocks, not one compound-return deployment record.

## Mathematical and isolation assessment

Protocol line 7 is correct over finite real numbers: on both sides of zero, g'(z)=25/(5+|z|)^2 > 0; the derivative at zero is 1. Oddness, sign preservation, strict ordering and the open (-5,5) range follow. At z=5, g=2.5; therefore line 9 correctly identifies a whole-channel response change. The transform retains the old rolling volatility denominator and does not preserve raw-gap ordering across different denominators.

The real-number claims must not be turned into strict floating-point guarantees. A direct `5*z` can overflow on finite float64 extremes, and stable evaluation can still round to exactly +/-5. Float32 can merge nearby inputs; centered normalization can change sign; normalizer clipping can create a further plateau. These are already recognized in the prior design review and protocol lines 9 and 19. They are implementation tests/reporting obligations, not evidence that the actual registered market domain fails or grounds to select a replacement formula after inspection. A numerically equivalent stable implementation is consistent with the registered transform.

Replacing the target in the frame before environment preprocessing is the correct intervention point (line 17). Both arms must disable the inherited daily mask. Different policy trajectories and account observations are expected consequences, while all unrelated raw frame values and scripted-action economics must match. The target's changed RMS and shared LayerNorm effects are part of this experiment, not accidental extra interventions. Independent per-arm normalizers do not invalidate the comparison.

## Access and readiness sequence

Lines 15-19 and 41 require the inherited exact source whitelist, timestamp-first cutoff, original initialization, control reproduction, causal prefix/availability checks, immutable timestamp-aligned artifact and source/runtime bindings. The inspected v4.110 helper implements completed-day availability by shifting its daily index one day (`audit.py:62-75`), and parses the timestamp before excluded OHLC values (`audit.py:47-54`). The cutoff and reconstruction recipe are compatible with the planned current TRAIN scope.

Bounded source preflight necessarily precedes a final readiness receipt that binds the resulting transform hash. It is not a market fit. Before invoking reconstruction helpers, implementation must verify the exact inherited source contract and code/runtime identities; the helper is not a standalone access authorization (`audit.py:35-40` merely validates the supplied record/path/hash). Default-registry `require_access` must still precede current TRAIN hashing/reading. Do not interpret direct helper reuse as permission to supply arbitrary source records or use a legacy reader. No new data access was needed for this review.

Final fit readiness must bind the actual transform, timestamp index, recipe/source/runtime/data pins and protocol. Checkpoint, normalizer, reload and terminal-observation handling must carry or resolve the same artifact identity, as required by lines 17 and 41 and the existing design review. This identity cannot be demonstrated by the old v4.109 pair schema alone: its `runner.py:73-81` only provides the inherited model/normalizer/contract pattern. That is an explicit pending implementation task, not an omitted design requirement. Current process inspection and readiness verification remain required immediately before launch.

## Recipe, gates and operational obligations

The six cells, three seeds, paired initialization, 262144 steps per cell, 16 rollouts and 1572864 total training transitions agree with the inherited runner. The three half-open score intervals imply 19735, 19735 and 19755 transitions; three blocks, two costs and two modes imply 72 primary streams. Deterministic replay and HOLD references are additional checks, not additional selected candidates.

The support, per-seed pooled/block improvement, one-percentage-point drawdown comparison, numerical allowance, stronger all-stream profitability/support/drawdown/full-horizon requirements and final dispositions match the inherited code (`v4.109 runner.py:59-72`). Legitimate adverse terminals remain outcomes; unexpected termination or accounting/integrity failure cannot become a passing screen. Direct friction multiplier assignment preserves the explicit fees. Post-load reseeding, saved HOLD summaries and exact replay are correctly required. The 36-hour budget, completed-update checkpoints, cooling, no automatic interrupted-cell resume, immutable outputs and no automatic formula/step extension are appropriate constraints.

One minor wording issue: protocol line 23 says `Fixed1024episodes`, while inherited protocol/core clearly specify **1024-step episodes**, not 1024 total episodes. The explicit inheritance resolves this without changing the scientific design. Spell out the unit in the implementation plan and assert it in readiness; do not reinterpret it as an episode-count target or edit the pinned protocol silently.

## Remaining gate

No implementation, source preflight or six-cell smoke is certified by this report. Required readiness evidence remains pending: safe numerical implementation, only-target and terminal handling, exact source/control/index checks, artifact identity through reload, paired initialization/reset schedules, lifecycle/budget/cooling/overwrite and evaluator/gate fixtures, plus independent implementation review. Preserve the old closed gates. A successful completed study would still need independent result review and a separately designed confirmation step.

**Unresolved blocking design findings: none. Minor clarification: 1024-step episode wording. Execution readiness: pending.**
