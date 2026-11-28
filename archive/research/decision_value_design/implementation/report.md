# Finite-class comparison implementation and readiness

The user-authorized runner, generated correctness tests and no-fit preflight are complete. **READY_FOR_BOUNDED_COMPARISON**, with live resource/source checks repeated at launch. No market policy has been selected, no historical model loaded, and no market inference or trading replay performed. Primary verification only; no independent reviewer verdict claimed.

## What was implemented

[runner.py](../runner.py) implements the fixed [protocol](../protocol.md): one shared candidate grid; exact float64 MSE/VALUE partition scores; common float32 rule semantics and means; original paired shuffle; twelve selected policies; rules frozen across all folds before scoring; both-cost economics; fixed controls/support gates; the 2,000-draw paired weekly readout; saved selected-rule/accounting verification; finite work/storage limits and no duplicate/automatic retry.

The selector streams feature columns and retains only the two winners plus runner-up objective scores and a shared candidate-grid digest. Six scans are bounded by 172,806 candidate score pairs. No PPO, neural optimization, hyperparameter search or production modification. A larger in-sample VALUE objective is a mathematical identity, never the scientific success criterion.

## Checks completed

- **26 generated tests passed**, including brute-force enumeration, distinct objective choices, negative/all-WAIT behavior, float32 boundaries, joint-shuffle candidate parity, history/prefix causality, literal cost/funding settlement, support and economic gates, weekly replay, resource admission, interrupted-run preservation, no duplicate attempt, and a complete generated selection/scoring/verification flow. [Test receipt](tests.json), [log](tests.log).
- Original v94 five feature/label/transform artifacts match both preflight and completion hashes. Six v63 label references match both their completion and v94 recorded reference hashes. Original TRAIN byte hash matches dataset manifest and v94 metadata; no protected dataset read.
- All exact chronological memberships, label maturity, 32-frame history availability, 60-column schema, continuous 15-minute timestamps and paired label permutations reconcile. Saved fit-only normalizer means/std also reconcile. Feature causality upstream is inherited provenance plus pinned derived arrays; no fresh raw-to-feature pipeline audit is claimed.
- Both cost scenarios reconcile **294,172 scalar cash-flow checks** over all declared fit/middle/outer memberships, both sides. Stress targets match both historical sources to the fixed tolerance. Original float32 execution-price quantization is retained before float64 label arithmetic.
- Three prepared fold files occupy about 8.3 MiB. No candidate scores or policy selections were computed on market data in preparation. No outcome-dependent parameter selection or displayed market-performance readout occurred.

[Final no-fit readiness receipt](../work/preflight.json) binds current runner/tests/protocol/access policy, input identities, runtime and prepared arrays. Successful no-fit preparation is not a profitable result or a successful policy fit. Current hardware availability is transient and is checked again at execution.

## One implementation correction before launch

Final source inspection found that the installed Windows psutil `swap_memory().free` denotes pagefile free space, not available commit. The first preflight had already completed its scientific data checks, but this resource-admission predicate was corrected before any market selection. The runner now reads `GlobalMemoryStatusEx` physical and commit availability separately. A generated regression rejects either resource falling below its own floor.

The [initial preflight](preflight_initial.json), [exact initially bound runner](initial_runner.py.txt) and [tests](initial_test_runner.py.txt) are preserved; their hashes reproduce that original receipt. Final 26-test results and corrected live admission passed. Prepared arrays and all source inputs were hash-checked and reused; the market label preparation was not repeated. The final receipt explicitly records the source rebinding and additional elapsed verification time. Scientific selector/economics/gates/protocol were unchanged by this correction.

## Limits and next action

The generated complete-flow test is invented evidence only. Primary saved verification uses the registered scorer plus direct selected-rule replay and rowwise objective reconciliation; it is not an independent proof of every line or a repeated full market grid search. Single-shuffle and weekly resampling limits, repeatedly consumed development periods and simplified fixed-notional economics remain as documented in the protocol.

The implementation/preflight task is finished. Next is exactly the bounded comparison, **High priority / High thinking**, with twelve finite rule selections and zero PPO fits. It has not been launched in this task. From the project root:

```powershell
python -B research/decision_value_design/runner.py run
```

Do not rerun `preflight` into the existing directory. The run refuses changed inputs/sources/runtime, an existing attempt, insufficient launch resources or invalid prepared artifacts. It preserves failure evidence and does not automatically retry. Readout and primary saved verification execute in the same run. No precise runtime estimate is asserted from generated fixtures; the first real scan will supply a meaningful timing observation.

Old CLOSE results and all negative gates are preserved. No collector, live orders, protected TEST/September, production edits, new automation or background run. Continuity predecessor bytes are preserved in [baseline_mapping.json](baseline_mapping.json).
