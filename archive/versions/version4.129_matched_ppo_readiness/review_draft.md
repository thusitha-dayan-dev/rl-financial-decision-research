# Independent implementation review — source pass in progress

Reviewer: readiness129_review, separate agent context, 2026-10-16. Scope currently source-only; no experiment, model initialization/inference, test execution or market access performed. This is not a READY receipt. Registered runner is not yet present and ongoing implementation is not treated as a failed completion claim.

Read: AGENTS.md, research_status.md, registry, v128 protocol/design review/ledger/next task, v129 approval/plan/ledger, core.py/safety.py/evaluation.py/references.py and current tests, pinned bridge/execution/normalization/network source.

## Findings sent to implementer

1. **Oracle improperly rejects ordinary clipping (blocking before READY).** `evaluation.decode` requires inverse-normalized cue magnitude exactly 2. With learned RMS the rare LONG/SHORT phase0 cue standardized values exceed clip_obs=5; inversion does not recover the original magnitude. Class information can remain valid, yet this check fails. Compare policy inputs against normalized/clipped class templates under the saved frozen normalizer, or equivalently demonstrate valid decoding without assuming a reversible clip. Keep direct corruption detection. `raw_obs` currently names inverse-clipped observations, not actual raw observations.
2. **Fill-level evidence missing (blocking protocol coverage before READY).** `evaluate` saves aggregates from BridgeEnv.last_info but not execution/fill prices or complete closed-trade ledger; local `trades=[]` is unused. Protocol section7 requires fills and independently reconstructed accounting. Capture successor-local pre-auto-reset execution and trade details without changing parent step physics, then independently reconcile cash, equity, fees, signed funding and returns. Existing aggregate identities are useful but not an independent fill calculation.

## Source assessment so far

- Obs81 appends four literal zeros after77 native inputs and Gym observation wrapping handles terminal observations before DummyVecEnv auto-reset; source respects unchanged environment physics.
- Common template seed1280000+seed and family construction seed1290000+seed are isolated using preserved Python/NumPy/Torch states. Every common recurrent/MLP/head tensor is copied; policy optimizer state remains empty. Environment seed restoration after SB3 constructors addresses their env.seed side effect.
- ContextPPO wraps inherited collect/train; no copied loss, altered padding or shuffle algorithm. It isolates collection/optimizer Torch states and NumPy update seed and observes native cyclic split calls. Numerical parity and actual mask evidence remain to be checked.
- Fixed-reference code uses generated environment paths and no model. The parquet guard points generated files into successor-local temporary storage; root data and historic model binary reads are audit-denied.
- Current tests cover basic counts/common init, wrapper terminal dimension/reset RMS count, HOLD/reward aggregate sanity and basic cue corruption. Remaining protocol readiness obligations cannot be marked passed until their executable checks and receipts exist.

## Pending scope

Review completed runner/contract/save/load, all defaults/pins, same-family signal/null identities, full RNG and optimizer parity, both recurrent reset streams, parent/wrapper trajectory parity, exogenous paths and market RMS matching, full mutation suite, topology/endpoint checks, fresh-controller finalization, process/cooling/cap/approval defenses, full resource feasibility. Check exact test receipts rather than infer from test names. No registered fits are authorized.
