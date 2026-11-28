# Reserved evaluation boundary (outcomes unopened)

This records the next decision boundary, not permission to label any candidate
profitable. User has authorized continuation; the boundary is methodological,
not a request for another user approval.

## Data inventory outcome

- TRAIN has been repeatedly used to choose hypotheses and inspect results.
- Validation was used in PPO selection/diagnostics. It can reject an apparent
  TRAIN signal that does not transfer; passing cannot make it an independent
  confirmation. Do not fit, tune or repeatedly select margins on it here.
- Existing v4.11 test has 49,140 rows, 2025-04-07 03:15 through
  2026-09-01 00:00 UTC, according to its manifest. Reviewed provenance records
  say it was built/structurally validated without performance evaluation.
  These records are not proof that nobody ever inspected its outcomes.
- September2-28 is reserved under another funding hypothesis with a failed
  gate. This experiment does not reuse or override that reservation.

## Sequence

1. Prepare both candidates with the fixed recipe on TRAIN. Persist decisions
   and final model hashes before evaluation data load. If both HOLD, stop this
   transfer branch without opening other outcomes.
2. If either active, perform the one registered development validation run
   specified in protocol.md. Keep inactive candidate and all negative results.
   No extra thresholds, folds, seeds or feature changes in response to it.
3. Only if the fixed development screen passes, design and freeze a one-time
   reserved evaluation. First audit prior-access evidence and account for
   selection of two horizons. Preserve a dated access ledger. A metadata-only
   audit may check file hashes; do not examine candidate performance early.
4. Before opening outcomes, establish model/feature-order hashes, execution
   clock/boundary conventions, fee and mark-proxy limitations, endpoint and
   sample criteria, pooled/monthly metrics, adverse-tail and drawdown reporting,
   dependence-aware uncertainty (calendar block resampling including HOLD
   periods), and treatment of two simultaneous candidates. Do not choose
   blocks, exclusions or minimum trades after seeing reserved results.
5. Publish all registered outcomes together and mark that period consumed
   even if sparse, negative, or inconclusive. A profitability claim requires
   more than passing an engineering screen; executable fills and prospective
   behavior still require validation. Never reuse a consumed test as fresh.

The candidate modules implement only steps1/2 when eligible. This file is a
prerequisite checklist for a later fully specified confirmation protocol, not
a complete statistical protocol and not authorization to skip its design.
