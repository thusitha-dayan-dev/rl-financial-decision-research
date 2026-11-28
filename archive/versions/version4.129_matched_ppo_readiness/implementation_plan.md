# Matched PPO runner implementation plan

> Execution: inline using executing-plans; independent whole-scope review at readiness. User already approved implementation/readiness, not registered training.

Goal: implement the reviewed v128 comparison, ending with READY or NOT_READY without launching12fits.
Spec: ../version4.128_matched_ppo_design/protocol.md. Python/PyTorch/SB3; successor-local only. Existing uncommitted versioned evidence and absolute-path contracts require the approved successor directory in this checkout, not an empty worktree excluding those artifacts.

Constraints: generated fixtures only; no market/old-model access. Shared28800s/2GiB including readiness,5h/20min cooling. Preserve originals and prior root bytes. Runtime checks cannot silently change scientific endpoint, seeds or gates.

1. Safety/contract: test denial of protected/external datasets, duplicate/output overwrite, budget/cooling and launch without separate approval. Implement safety.py with process-scoped data guards, atomic receipts, active-session accounting and immutable pins. Fixed cell/evaluation topology and gate in contract.py; test missing/duplicate/control-failed and all predefined result branches.
2. Scientific adapter: tests before core.py. Append zeros77->81 incl terminal; simplepad81->128; assert488676/330756counts and common initial tensor equality, same-family signal/null identity. Ordinary PPO RNG contexts, native shuffle/padding, liveRMS/reward invariants. Never copy PPO loss implementation.
3. Evaluation: evaluate.py saves fixed arrays/ledger/probabilities/oracle identities with fresh reloads and action replay. Tests cover parent/wrapper transitions, reset-only episodes, finite normalized cue, null/HOLD/reference gates, corrupted cue/RMS/schema. No model inference outside disposable readiness scope.
4. Controller/readiness: runner.py private workers/fresh process, run blocked without explicit fit approval; all saved artifacts and endpoint/matrix verified before completion. Synthetic small smoke exercises finalization fresh process. Benchmark bounded single generated rollout/update for each family only if controls pass; conservative fixed12fit feasibility must fit percell1800s and sharedcap/reserve or NOT_READY. Test interrupted worker/budget/no falsecompletion.
5. Independent final review, fix scope-appropriate bugs and rerun only affected checks; bind source/runtime/results. Update progress/root coherent; separately request fit approval only if READY. If protocol blocker prevents exact implementation, document NOT_READY without filling the gap with a new study.

Review focus: auto-reset observations/RMS; controller initialization; RNG/action-dependent path drift; final-step before optimizer ambiguity; approval/budget bypass. Tests must explicitly check these, not only mirror dictionaries.
