# EMA entry diagnostic implementation plan

> Execute inline using executing-plans, tests first; independent readiness and final review via requesting-code-review. User already authorized this bounded diagnostic.

Goal: capture missing eligible-state probabilities on exactly reproduced v114 traces without changing the policy or environment.
Spec: protocol.md; architecture: version-local replay.py imports pinned v113 runner/core explicitly, adds observation-only hooks, validates saved evidence and emits compact NPZ/JSON. No production edits.

1. Write test_replay.py: real native fixture eligibility at cooldown/position/affordability boundaries, probability validation/no-eligible cases, exact trace mismatch and RNG-preserving single-call hook. Observe RED.
2. Implement replay.py eligibility/reason, capture hook and summary, frozen state identity; synthetic original-versus-instrumented recurrent prediction verifies same stochastic action/state/RNG, no double pass. Observe GREEN. Use only existing dependencies.
3. Inspect saved artifact coverage, prepare immutable input/source manifest and approval binding. Verify predecessor manifests with preserved root mapping; source/runtime/data guards; exact36matrix and budget. Independent readiness before market replay.
4. Run once in exclusive out, one CPU stream at a time, checks every256steps. Verify every full trace/ledger and save telemetry. Stop on integrity/budget failure with exact pending pieces.
5. Independent final audit of stored counts/probabilities/artifact hashes and conclusions. Update root README/status/current ledger with prior bytes preserved; save final manifest. No subsequent training auto-launch.

Review focus: auto-reset at terminal must not corrupt entry capture; sampled capture must preserve RNG; available observation mask excludes native affordability; no cross-trajectory causal interpretation; final-normalizer state must remain frozen. Tests cover boundary classification, sampled hook identity, corrupted saved traces and invalid probability topology; real replay checks terminal ledger and unchanged tensor/RMS identities.
