# Independent implementation review — findings and resolution

All five findings below were resolved before final readiness approval; see readiness_review.md/json for the artifact-bound decision. This review authorizes no market run and makes no profitability claim. Reviewed AGENTS.md, data-use registry, current status/ledger, v116 protocol/design review, and v117 code/tests. No market payload or original-model inference was used. The existing synthetic smoke was observed, not duplicated.

Important findings sent to the coordinator:

1. Save a source-bound audit of total-budget/progress consumers and pin the relevant installed runtime files. The inherited original pins cover RecurrentPPO and VecNormalize, but not BaseAlgorithm, OnPolicyAlgorithm or FloatSchedule/ConstantSchedule. Inspection confirms the selected recipe has constant learning rate and clip range and disabled value clipping; save this evidence before readiness.
2. The comment promising tampered optimizer rejection in test_runner.py is followed only by a schedule-length assertion. Test the actual compare_prefix failure path for policy, optimizer, RMS/settings and schedules, including RNG restoration after rejection. Generic equal() tests do not exercise archive inspection and full verifier wiring.
3. The actual execute() path should verify all 384 pair manifests/hashes and expected metadata before accepting completion. The initial implementation verifies middle/final pairs through evaluation but only the synthetic smoke validates every saved pair after execution. A completion hash of an already-damaged checkpoint would otherwise seal the damage without detecting the pair discrepancy.
4. Concurrent-trainer detection omits the pinned original command `python versions/version4.113_daily_ema_comparison/runner.py run`. Include applicable legacy runner/trainer commands and a negative fixture for unrelated processes; do not kill any process.
5. Cooling overshoot is written only to the transient cooling phase of rest.json and then overwritten by the active phase. Persist historical cooling events so final artifacts retain the required boundary-overshoot evidence, and test that history.

Positive findings:

- Prefix comparison directly inspects archive policy/optimizer and detached pickled normalization state; it does not reconstruct another policy in the fitting process. All RNG families are finally-restored.
- Comparing persisted observation/return RMS and settings, while excluding unpersisted live returns from the old reference, is appropriate. CPU/CUDA continuation tests include live returns, recurrent state, rollout arrays, environment fields and subsequent actions.
- Completed-update checkpoint placement follows the original callback lifecycle. The installed loop calls train() before the next rollout-start checkpoint and before training-end.
- Evaluation retains the original evaluator and single distribution call, all four mode/cost combinations, terminal accounting and adverse liquidation behavior. The final primary gate is the original screen(); temporal response is separate.
- Exclusive output creation rejects overwrite/resume. Explicit execution approval and readiness are checked before market access. Native data access remains TRAIN-only and guarded.

Resolution: runtime_audit.json and the final pins bind nine relevant installed modules; actual comparator tests reject policy/optimizer/RMS/schedule mutations and restore RNG; validate_saved runs before actual completion and checks all pair hashes/metadata/archive CRC/endpoints; legacy runner detection has positive and unrelated-process negative tests; cooling_events.jsonl retains break/overshoot history. The continuation fixture additionally crosses automatic episode resets on CPU and CUDA. Independently reran all 17 tests successfully, verified the fresh six-cell smoke/source bindings, and checked sealed pins and current process/disk evidence. No unresolved implementation blocker remains. Root documentation finalization is the coordinator's responsibility.
