# Independent review closure

Pre-run review was interrupted by usage limits and then resumed to completion;
it was not skipped. [The receipt](pre_run_review.md) records the final code and
test hashes and resolved findings: measured loss inputs persisted, per-measure
RMS preservation checks, and the actual gradient/Adam helper source pin.
Before launch, four focused tests passed and the final full suite passed477tests
in61.130seconds. No pinned probe implementation changed after that run.

The registered probe finished on2026-10-08 in24.345active seconds. It covers
12checkpoints,48recurrent minibatches and144discarded Adam steps, with zero
original optimizer steps. Main verification checks62probe artifacts. The
saved-only independent audit additionally checks300files across the source and
parent evidence chain, including checkpoint policy/Adam tensor digests. It
reconstructs GAE, normalization, sequence row IDs/padding, losses, probabilities,
group summaries and local probability changes. It does not perform inference
or independently reconstruct gradient vectors or Adam displacement.

## Audit failures and repair limits

Three failed attempts remain preserved along with their exact helper versions:

- [Attempt1](independent_audit_attempt1.json): a fixed Gram-to-norm tolerance
  failed. The first discrepancy was0.0000100041 in a278,532element float32
  gradient; cancellation was mild, not its demonstrated explanation. The
  initial scalar installed-gradient check also incorrectly omitted the relative
  part of the runner's existing elementwise assertion.
- [Attempt2](independent_audit_attempt2.json): subtracting separately reduced
  full/actor Gram matrices left7.45e-9, beyond the audit's1e-10near-exact check.
- [Attempt3](independent_audit_attempt3.json): all numeric checks completed but
  JSON serialization rejected a NumPy scalar. Bound arithmetic was converted
  to Python float/float64; no evidence or probe code was changed.

The repaired audit applies dimension-derived float32 forward-error bounds only
to norm/clip and Gram-partition consistency. The maximum observed relative norm
discrepancy is4.20165e-5. The conservative reduction factor is0.0168823, and the
largest squared discrepancy consumes0.0018543of its derived bound. These checks
establish compatibility with reduction precision; they are weaker than exact
gradient reconstruction and do not prove rounding is the unique cause.
The installed PPO elementwise gradient comparison in the runner remains the
primary gradient check (atol2e-6 plus rtol3e-5). A norm-based bound on a saved
maximum error cannot independently recheck each coordinate. These limitations
are retained in the final [independent receipt](independent_review.json).

The final audit succeeded without changing source models, probe outputs,
learning settings or research thresholds. Combined registered run, successful
audit, failed attempts and recorded numeric diagnostics/bound tests took
39.440active seconds, below1800seconds. Discarded updates were not promoted.
The reviewer also checked conclusion figures; null policies' local probability
improvements are an explicit limitation of interpreting these updates.

On2026-10-12 the coordinator resumed the unfinished reporting work, reran the
read-only probe verifier and verified receipt/source fingerprints before closing
the report. No original evidence was regenerated or overwritten.
