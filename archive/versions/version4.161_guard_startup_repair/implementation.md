# Startup verification repair — candidate only

User approved this repair with “hari karanna”. Scope is version-local code and pure mechanical regressions; no training, market replay, production change, budget extension or launch.

## Change

The real worker already calls `require_launch()` before installing its payload audit. That function performs complete predecessor membership/hashes and all pinned source/runtime/artifact hashes in the same worker process. Keep that verification exactly as it is.

After audit activation, replace the redundant second `source_verify()` with `bound_pins(authorization)`. This reads `pins.json` once, hashes those bytes against the launch authorization's `pins_sha256`, and parses the same buffer. Missing, replaced or unbound metadata fails before data configuration. No ancestor binary is reopened by this helper.

The audit hook is byte-identical to v159. There is no new binary allowlist, hash-access exception, disabled guard or broad permission. The normal approved TRAIN/transform and historical initial-pair permissions remain unchanged. Integrity-only readiness binaries are checked before the guard and are not consumed by model learning.

This removes redundant checks, not the original full same-worker integrity check. It is a point-in-time source verification; it does not claim protection against a hostile process modifying runtime files after verification. Existing scientific input/pair checks remain unchanged. It does not turn the Python audit hook into an OS sandbox.

## Verification

`test_startup.py` runs nine isolated subprocess tests using dummy byte files with the 18 historical conflicting path names. No original binary payload is opened. Real worker control flow, predecessor hashing/membership, inherited pins hashing and the audit hook run together. Ownership/authorization wrappers, runtime metadata/setup, budget, data configuration and fit/evaluation are explicit test stubs; the authorization wrapper still invokes the real full source verification. This is not a full live launch-readiness test.

The original worker reproduces `PermissionError`. The repaired training and evaluation worker branches reach their stubs after one full verification. Changed predecessor content/membership, changed source, changed/missing pins and missing authorization binding fail before configuration. Direct ancestor reads/writes/deletion/rename, reserved TEST/VAL/September-shaped fixture reads, unknown model reads and a simulated network audit event are denied. No network connection is attempted.

Initial seven tests yielded four expected failures before the repair, then seven passed. Final nine tests add predecessor membership and evaluation-branch coverage. Explicit test command:

```
python -B -m unittest test_startup -v
```

Run from this directory only. Do not run generic test discovery. `verify_candidate.py` checks preserved inventories, prior manifest via root baseline mapping, unchanged guard/modules and AST equality of all scientific fit/evaluation/controller definitions. No scientific libraries or datasets are imported by that verifier.

## Integration boundary

This directory is a reviewed patch candidate, not a runnable recovery package. It deliberately has no `launch_approval.json`, scientific pins or readiness stop. Copied accounting/ownership/provenance paths are not a newly approved launch contract. Do not run `runner.py run`.

A separately authorized successor must incorporate the repair into its pinned source set, explicitly account for this worker-only source difference (the old runner byte-equality assertion would correctly reject it), preserve unchanged scientific function identities, run guarded readiness under its actual launch contract, and obtain independent launch-binding verification. No one may silently remove that equality guard or reuse old approval hashes.

The remaining allocation was already below the 43,200-second first-fit reserve before this repair. Carry all v160 closed debt plus this repair's recorded work into any later budget decision. No budget increase or scientific retry is part of this task.
