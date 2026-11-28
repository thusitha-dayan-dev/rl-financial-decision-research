# Independent stopped-run incident review

Verdict: **incident diagnosis verified; scientific comparison INCOMPLETE_OR_INVALID**. This is a completed scoped incident review, not a passed final scientific comparison. Reviewer `/root/v131_failure_review` used read-only source/JSON/file hashes and inert numeric pickle inspection. No model loading, environment construction, fitting, inference, replay or market data access occurred.

## Verified evidence

- `version4.130_budget_reconciliation/run/evaluation_1792194137774176700.log` and its request identify evaluation14: custom signal seed42 final262144 deterministic. `pairs.load` rejects the normalizer digest before `ContextPPO.load`; this is not evidence of a failed optimizer fit or trained-policy economic failure.
- All12 `run/*/training.json` independently satisfy262144steps,16updates,1024completed/1032generated episodes and4096clock opportunities. Each ordinal endpoint, rollout count, native optimizer bounds, recoverable padding mask bytes/hashes and2048valid rows pass. Paired path/RMS and common cyclic/mask prefix checks pass.
- All24 `step_*/pair.json` metadata/contracts/endpoints and72 model/normalizer/RNG file hashes pass. All188 pinned source/artifact files and22 runtime files match. Paired initial common and signal/null weight digests agree. This establishes saved digest equality; actual tensor deserialization was deliberately excluded.
- `failure_audit.json` finds all12 final RMS tuple pickle hashes fail after inert reload while12initial hashes match. `numeric_hash_proof.json` demonstrates unchanged values/types/shapes can reconstruct each original stored hash. I independently reproduced all24 successes: allocate arrays with canonical float64 dtype, copy identical raw values, confirm identical dtype/shape/bytes, then protocol4-pickle the RMS dictionaries. This isolates a dtype-object/serialization-graph-sensitive identity check, rather than lost numeric statistics. No saved normalizer was edited.
- `core.digest` hashes protocol4 pickle bytes; `evaluation.norm_digest` feeds RMS object dictionaries into it. Pickle graph sharing is therefore part of identity. Reviewed `selective_normalization.py` and installed SB3 `vec_normalize.py` show save/load/set_venv do not change RMS numerics. Evaluation flags are not included in the digest.

## Scope and limitations

Only12reference and2initial-policy evaluation summaries exist; failed job14 has no completed final-policy result. Full84passes,24reload checks,60action replays, ledger readout and final scientific review remain incomplete. Original v128 decision hierarchy requires INCOMPLETE_OR_INVALID, with no architecture superiority, market root-cause or profitability conclusion. Previous negative gates remain unchanged.

The main audit's replay glob incorrectly points to `run/replays/*.json`; its companion `numeric_hash_proof.json` uses the actual `run/evaluations/*/action_replay.json` layout and confirms zero. This correction does not weaken the diagnosed failure. This review does not independently deserialize model weights or verify every saved trace's economics.

## Next-task assessment

A separately approved **no-refit normalizer-identity recovery and remaining registered evaluation** is justified. Existing completed fits need not be discarded for this verifier defect. Recovery must live in a successor with old sources/pairs unchanged, retain their original contracts through an explicit identity bridge, and use a value-based RMS digest that is stable across serialization while detecting changed counts/means/variances. Tests must cover trained-state float64 scalar/array dtype sharing, fresh-process roundtrips, numeric mutations and wrong pair/schema; matching raw file hashes remains mandatory. Do not merely delete the old guard or overwrite its expected hashes.

Retain14completed passes only after receipt/hash verification; then complete the remaining70 fixed passes and60registered replays without fitting or selecting new paths/checkpoints. Any partial failed unit must be preserved and restarted only under explicit recovery approval. Reconcile all failed-attempt/preparation/review active charges and cooling before readiness; retain36000seconds and2GiB ceilings, no hidden reset or extension. Full saved-result verification is still required before the fixed v128 classification. This document does not authorize execution or claim recovery readiness.
