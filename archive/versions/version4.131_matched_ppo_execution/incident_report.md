# Stopped evaluation: normalizer serialization identity

Status: INCOMPLETE_OR_INVALID under the original v128 decision hierarchy. All twelve fits finished, but the registered evaluation/readout did not. There is no custom-versus-simple scientific conclusion and no market profitability conclusion.

## Completed and missing work

The controller stopped at 2026-10-17 05:12:20 Asia/Colombo (status/stderr modification timestamps). The first final-policy evaluation, index14 custom_signal_42 / 262144 / deterministic, raised `ValueError: Normalizer hash` in pairs.load before loading that policy. The controller recorded stopped and did not retry. Actual Python process enumeration at this heartbeat found no surviving controller or worker; the separate read-only monitor is not training.

Saved evidence: all12 training records report exactly262144 transitions,16updates,4096scheduled opportunities,1024completed and1032generated episodes. All24 initial/final pairs have their three recorded file hashes intact. There are14 saved evaluation summaries:12references and two initial-policy evaluations. Seventy evaluation passes, all60 action replays, consolidated readout and final scientific result verification remain outstanding. No run/completion.json exists. A complete fit is not a complete experiment.

## Cause and evidence

`evaluation.norm_digest` hashes a protocol4 pickle of the observation/reward RunningMeanStd dictionaries. `pairs.save` records that in-memory digest after saving the normalizer; `pairs.load` compares a newly serialized loaded object against it. The digest depends on NumPy dtype object sharing, not only numeric statistics. After load, observation-array dtype objects and scalar dtype objects can be numerically identical yet have different pickle memo references.

The read-only inert inspection checked all24 normalizer files against their recorded file hashes without constructing an environment, loading a policy or running inference. All12 initial statistics hashes match; all12 final statistics hashes fail the existing guard. Reconstructing only array buffers using canonical float64 dtype, with identical scalar types, shapes, dtypes and numeric bytes, reproduces the EXACT originally recorded digest in all24 cases. This establishes a serialization-sensitive identity guard defect, rather than evidence that the saved numeric statistics were lost. No saved bytes were changed. Recovery must retain file/settings/endpoint/contract identity checks and demonstrate numeric equivalence; simply removing the hash assertion is not acceptable.

Evidence: [numeric proof](numeric_hash_proof.json), [inspection](failure_audit.json), [independent incident review](independent_incident_review.md). Source locations: v130/core.py digest, evaluation.py norm_digest, pairs.py save/load; pinned selective_normalization.py and SB3 VecNormalize load/set_venv do not update RMS statistics on load. The first inspection's replay glob used an incorrect layout; numeric_hash_proof.json corrects it to evaluations/*/action_replay.json and confirms zero. This correction does not change any study artifact.

## Integrity and resource scope

188source/artifact pins and22runtime pins match. The v130 stage manifest verifies through the v131 original baseline mapping, including preserved predecessor roots and old readiness stop. The independent incident review checks endpoints, paired initial/common identities and saved rollout/mask topology; these checks do not replace pending policy reload/replay verification. Original stopped files are inventoried in stopped_inventory.json. Current pre-incident root documents and ledger are preserved by incident_baseline_mapping.json before status correction.

The last runtime budget receipt is20214.2101991active seconds, not a final accounting stop. It precedes the last worker's failure and excludes this later diagnostic work. One recorded1200.0000921s cooling interval completed. The final incident accounting receipt conservatively charges the continuous fit-session interval through incident closure, including the stopped waiting period; no historical debt is refunded. Original budget.json is preserved. Storage measured337763413unique physical bytes across v129/v130, below2GiB. No OOM, storage-cap or time-cap exception is present in the failure trace; the confirmed stopping condition is the normalizer guard.

## Current decision

Pause the heartbeat and await separate user approval for one no-refit recovery task. Preserve all12trained endpoints and all prior negative gates. A successor may repair the research verifier, demonstrate lossless normalizer identity and rejection of corrupted statistics, obtain independent readiness review, and then complete only the missing registered evaluation/replay/readout within the unchanged36000active-second/2GiB ceiling. It must recheck remaining feasibility including incident debt before any execution. No new training, protocol modification, production changes or market access. If matching or remaining resources cannot be established, stop and disclose the blocker rather than bypassing a guard or extending the budget.
