# Prelaunch review — v4.78 checkpoint path diagnostic

Reviewed 2026-10-08 against the frozen diagnostic protocol. Scope: runner,
seven tests, protocol, relevant parent pin/budget code, and installed
sb3-contrib recurrent policy source. No study run, saved-model loading,
training, market-data access, or edits to runner/tests/protocol occurred.
The requesting agent reports seven passing tests; this reviewer did not
independently execute them. Full-suite results were pending at review time.

## Strengths

- The 60-trace topology and balanced inputs match the stated design. The
  reference/scoring split occurs on complete episode boundaries, and the
  independent shuffled labels are fixed before inference.
- Installed `get_distribution` uses exactly the three hooked modules.
  With one time step per call, the LSTM hook's squeeze is faithful in both
  the reset and fast carry paths. The synthetic test compares hooked and
  unhooked probabilities with restored RNG state.
- Inference is under `no_grad`; no training or optimizer calls appear.
  Hooks/modes are restored in `finally`, and model/optimizer/normalizer
  digests bracket each checkpoint's traces. Existing output is rejected.
- The protocol correctly limits centroid and dropout interpretations;
  stochastic masks are technical repetitions, and reset/carry results
  must remain separate. No new promotion gate is proposed.

## Important findings to fix before launch

1. **Enforce the promised budget boundaries around file operations.**
   `experiments/checkpoint_path_probe.py:154-175`, `:128-135`, and `:187`
   perform whole parent verification chains, checkpoint loads, file writes,
   and hash loops without intervening budget checks. In particular,
   `source_pins()` calls `gate.verify_gate()`, whose nested parent checks
   hash many artifacts, and verification hashes all 61 new artifacts
   before the next boundary. If the cap expires during these phases,
   multiple additional files and even checkpoint deserialization can run
   before exhaustion is detected. This does not satisfy the protocol's
   per-file, one-unit overshoot promise. Add budget boundaries to each
   local load/save/hash operation and a budget-aware read-only path for
   recursive parent verification, without modifying frozen parent sources.
   Check immediately before final completion writes. Cover expiry during
   hashing/loading/verification with small fixtures and an injected clock.

2. **Make standalone verification enforce the full frozen contract.**
   `experiments/checkpoint_path_probe.py:126-129` checks only supplied
   manifest source entries, so an empty or truncated `sources` object
   silently removes pin checks. Manifest topology and budget are ignored;
   six duplicated frozen-state entries also satisfy the length/equality
   check. More consequentially, hashing the parent manifest/completion
   JSON alone does not verify the source/runtime/checkpoint files they
   reference: subsequent parent artifact or dependency drift can still
   produce a successful standalone verification receipt. Validate exact
   manifest membership and values, unique frozen-state membership equal
   to `CELLS`, and the transitive parent chain with the same bounded,
   read-only checks used before inference. Validate recorded completion
   time against the 1,800-second cap. Add rejection fixtures for missing
   source pins, wrong recipe, duplicated cell preservation records,
   transitive parent drift, and over-budget completion.

## Scientific interpretation

The diagnostic can describe where this particular centroid readout weakens
and how outputs change under resets and inference dropout. It cannot establish
irreversible information loss, training-time dropout causality, or which
single training change will repair the failed custom seeds. The protocol
already states these limits adequately. Paired nuisance values at a current
time step do not imply identical recurrent histories in carry mode; retain
the separate reset comparison when discussing counterfactual effects.

## Declined to judge

- Economic learning or production trading readiness: outside the synthetic
  diagnostic scope, and no market data were accessed.
- Actual localization results and saved-model performance: no inference run
  or saved-model loading was authorized for this review.
- Unrelated dirty files and broader refactors: explicitly excluded.

## Assessment

**Initial verdict: ready to launch with fixes.** No critical scientific or
hook-path defect was found. The two important findings concerned explicit
budget and provenance gates.

## Follow-up review

The revised runner adds exact manifest and frozen-cell checks, read-only
transitive parent validation, completion hashes, and a recorded elapsed-time
check. These resolve the provenance finding. Local load/save/hash/summary
operations now use before/after checks. The inherited source-chain check is
explicitly documented as a single atomic budget unit; that narrower overshoot
contract is accepted. The agent reports ten focused tests passing; this
reviewer has not run inference or independently executed those tests.

One important budget issue remains at finalization: `run()` records
`result.active_seconds` and then performs four writes and three file hashes
without another budget boundary. A near-cap run can exceed 1,800 seconds there
and return complete. Add boundaries to those operations and a final boundary
after status writing, so exhaustion follows the existing incomplete path.
Standalone verification should check status elapsed time as well as the
earlier result timestamp. No additional scientific or hook defects found.

**Current verdict: hold for this final budget correction.**

## Final closure before launch

Inspected the final correction: all completion writes and hashes now use
before/after budget checks, including the last status write. An overrun
there raises into the existing incomplete-result handler. Both result and
status elapsed values must be finite, nonnegative and below 1,800 seconds.
The added fixture covers invalid status times and a boundary exception after
an atomic write. The final budget finding is closed.

**Final verdict: ready for the authorized bounded launch, subject to the
coordinator's final full-suite check.** No important findings remain in this
scope. The coordinator reports eleven focused tests passing in 2.020 seconds;
the final full suite was still running when this closure was written. The
reviewer performed no model loading or inference.

Reviewed SHA-256 source identities:

| File | SHA-256 |
| --- | --- |
| `experiments/checkpoint_path_probe.py` | `3f9834649f4bca0b79e98e499d224616162b3fa4d634219b2040313ef73ab24e` |
| `tests/test_checkpoint_path_probe.py` | `07d8665a2d3daa46958d6793c87070e87b7b97b4eb3e16d418e4235e77f9b536` |
| `versions/version4.78_checkpoint_path/protocol.md` | `3f2bc5ee96d0c2925f8db53da23641bc3e2a357ed4f04bf41a32fbc72ad787ac` |

## Postrun independent review closure

The main runner completed and numerically checked all 60 traces. A separate
saved-array helper independently checked the 12 evaluation-mode traces only:
36 stage centroid readouts using the first 64 steps as references and final
64 as held-out observations, plus policy accuracy, recall and target
probability. Every checked value matched. It also checked membership and
equal before/after digests for six frozen checkpoints, the three completion
hashes, and hashes of inputs and the 12 inspected trace files. This independent
check does not claim a second arithmetic replay of the 48 dropout traces.

The successful receipt is `independent_verification.json`. The single
independent numeric execution took 0.8440095998812467 seconds; combined with
the runner's final status time it totals 29.623377999989316 seconds, below
the 1,800-second cap. The helper SHA-256 was rechecked as
`c29f4711c82cfb2a2482690a08ec5795014f25dfe56457a0ff0fc265969739c2`.
No model was loaded, no inference or training ran, and no market data were
read by the independent reviewer. The numeric check was not repeated during
this closure. The final test log records 417 tests in 50.371 seconds, `OK`.

Reviewed the report and corrected conclusion wording: a readout-versus-policy
gap remains at the actor MLP representation, approximately 12.11 and 13.61
percentage points for failed custom seeds 43 and 44. Those values are not
described as the largest gaps across stages. The conclusion correctly treats
this as readable cue structure under a different decision rule, without
claiming a faulty head or a causal training remedy. Reset and dropout findings
remain limited to this fixture; profitability and production changes are not
established.

**Postrun verdict: closed.** No remaining important scientific-report finding
was identified within the reviewed synthetic scope.
