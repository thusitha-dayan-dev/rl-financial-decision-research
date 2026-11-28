# Longer-budget runner implementation evidence

Implementation and synthetic verification are complete. This is readiness evidence, not a new market result. Independent final readiness is recorded separately in readiness_review.json; actual execution still requires a user approval bound to pins.json.

## What is new

- The version-local runner implements the reviewed v116 comparison: six fresh 1,048,576-step fits, 384 completed-update model/normalizer pairs, 108 unique evaluation streams and 18 deterministic reload repeats. All fitting precedes evaluation. Production code and the scientific recipe remain unchanged.
- Actual 262,144-step scientific state must exactly match the corresponding v114 policy tensors, optimizer state, persisted normalization RMS/settings and visited reset schedules. A mismatch stops the batch. Direct archive inspection preserves all RNG families and does not construct another policy inside the live fit.
- The 17-test suite passed, including CPU and CUDA prefix/continuation identity across synthetic episode resets, actual policy/optimizer/RMS/schedule mismatch rejection, original/instrumented evaluation identity under all four mode/cost combinations, legitimate adverse termination, no overwrite, missing approval, legacy concurrent-run detection, finite I/O failure and retained cooling history. See test_receipt.json and review_green.log.
- The fresh six-cell synthetic lifecycle passed in 80.002 seconds with 384 pairs, 108 unique streams, 126 evaluation passes and 1,918 completion-manifest entries. It exercises the shared final verification path. It uses reduced rollouts and synthetic observations; it does not establish market learning or full-size timing. See smoke_receipt.json and smoke.log. The earlier smoke receipt is preserved as smoke_before_review.json.
- The installed progress-consumer audit and nine runtime source hashes are saved in runtime_audit.json and included in pins.json. The selected learning rate and clipping schedules are constant; disabled value clipping adds no schedule. Total-budget metadata and stopping differ intentionally. Synthetic tests support prefix equivalence; the actual market prefix gate remains mandatory.
- All 384 saved pairs are verified before completion, including pair hashes, expected metadata, ZIP CRC and archived endpoints. Cooling starts/ends and safe-boundary overshoot survive in cooling_events.jsonl. Relevant existing trainers are detected without terminating unrelated processes.

## What earlier evidence already answered

v114 completed the short-budget EMA comparison but failed the unchanged trade-support gate: INSUFFICIENT_SUPPORT. v115 explained deterministic versus sampled activity using frozen policies; it did not establish whether 262,144 training steps were sufficient. Those conclusions remain unchanged. Sources: ../version4.114_status_io_recovery/conclusion.md, ../version4.115_ema_entry_decisions/conclusion.md and ../version4.116_ema_budget_design/protocol.md.

The five implementation-review findings were verification/operational gaps, not demonstrated causes of historical trading losses. Their resolutions do not establish profitability or identify a primary PPO failure cause.

## Remaining uncertainty and decision

The single new scientific question is whether the registered EMA control/soft comparison changes at 1,048,576 steps under the same settings. It requires the separately approved market batch. This is not an architecture, reward, entropy or feature sweep. The original final economic gate and the separate within-arm budget-response rule are fixed before launch. Neither a negative result nor a positive development result alone establishes asymptotic learnability or out-of-sample profitability.

No market training, new market inference or market payload read occurred in this implementation stage. Readiness used the guarded TRAIN digest and existing source/artifact inventories. Protected TEST/September, collector and live orders remain excluded.
