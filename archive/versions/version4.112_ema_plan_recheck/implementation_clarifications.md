# Binding interpretation for implementing the reviewed v4.111 protocol

This clarification preserves the pinned protocol and every economic gate/formula/budget. It resolves units from the explicitly inherited v4.109 source; it is not a new experiment.

1. `Fixed1024episodes` means **fixed 1024-step episodes per environment**, not a target count of 1024 episodes. The training endpoint is 262144 transitions per model across 8 environments. Test the episode cutoff independently of the rollout size2048.
2. Evaluate the same rational formula without multiplying extreme z by5 first, e.g. float64 `5 * (z / (5 + abs(z)))`; reject nonfinite input/output. Finite precision may round to±5 and merge values. Do not assert strict bounds/injectivity for all machine floats or select another formula after seeing outcomes. Document actual-domain collisions as required by111.
3. Verify exact inherited48-container contract, source identities/runtime and guardedTRAIN access BEFORE helper calls. Bounded source preflight produces the immutable transform; final training readiness binds that artifact before any model fit. Helpers alone are not access guards.
4. Both control and soft arms retain every daily channel; disable inherited daily masking in both. Immutable transform/index identity must accompany savedmodel/normalizer pairs and reload/terminal paths; old109pairmetadata alone does not establish the new binding.

Items2-4 restate existing reviewed obligations. They are not additional evidence that implementation readiness has passed. Future implementation must link this file and111protocol; no production changes or fit performed in this recheck.
