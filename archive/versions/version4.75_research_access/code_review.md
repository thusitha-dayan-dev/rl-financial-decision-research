# Independent Tasks 1–2 source and synthetic-artifact review

Reviewed 2026-10-07 against Tasks 1–2 of the research-recovery plan and the
original v4.34 gradient-attribution protocol. This is a scoped review, not an
exhaustive project audit. No raw market data, protected outcomes, collector or
market-model training was accessed. Implementation was not edited by this
reviewer. The coordinator was notified of findings as they were identified.

## Findings and disposition

1. **P1, corrected in source; accepted output still requires verification.**
   Initial `frozen_gradient_completion.py` computed component gradients but did
   not save their global/group norms or shared actor/critic cosine. These are
   explicit original-protocol outputs, so the initial 144-clone run did not
   close the exact experiment. Current source records
   `component_gradient_norms`, `component_group_norms` and
   `shared_policy_critic_cosine`. The original run and its source are preserved;
   the revised protocol names `reviewed_run` as the corrected completion.

2. **P2, corrected in source.** Initial `verify_probe` checked 48 rows and eight
   rows per parent, permitting duplicated batch/mode rows in place of missing
   cells. It also did not enforce the declared zero original optimizer steps.
   Current `validate_topology` compares the exact 48-key set, row count, all
   three variant names, and zero original steps. A duplicate-row regression
   passes. The test's nonzero-step assertion currently retains the duplicate
   row; restoring valid topology first would isolate that second predicate.

3. **P2, open at this review snapshot.** `verify_probe` checks hashes and replays
   batch metrics but never validates `rollout.npz` endpoint shapes or its
   action/target/reward alignment; it also does not explicitly require 128
   valid rows in each replay batch. Run-time checks cover these, and independent
   inspection confirms the initial saved arrays satisfy them. Nevertheless,
   the promised verifier of exact endpoints should validate six `(128, 4)`
   rollouts, aligned synthetic rewards and all 24 masks with exactly 128 valid
   rows before writing a successful verification receipt. Add focused malformed
   shape/mask regression coverage before final closure.

4. **P2, coverage gap.** The new tests exercise nonzero Adam history and weight
   decay, but do not assert that inactive critic parameters with that history
   remain unchanged in the actor+entropy-only successor. The inspected helper
   correctly uses `grad=None` for inactive parameters. The plan explicitly
   requests this case; a small synthetic regression should demonstrate zero
   displacement and unchanged moments for the inactive parameter while the
   active parameter changes. This is a test gap, not an observed wrong update.

## Access policy and source preservation

The gate imports no market/model reader, rejects unknown paths and purposes,
requires a valid declared development record, resolves project paths, rejects
duplicate/escaped canonical records, and checks hardlink identity against
denied records. Reserved test/September roles cannot gain permission through
the permitted-purpose field. The main evaluator calls the gate before file
existence checks, saved-pair verification, deserialization and evaluator/env
construction. The inspected import paths do not load market datasets at module
scope. Nine focused synthetic access tests passed in this review, including
the AST-isolated real evaluator loader with reader spies.

The policy is prospective path-based research control, not an OS sandbox or a
content/chronology classifier. Unchanged legacy entry points remain outside this
scope. Unknown September paths are denied; copying different content over an
allowed TRAIN path is not detected by this interface.

The preserved evaluator baseline SHA256 is
`ed39f61aff937338dcc1234c32ff45bcdee079d89c78d74acefd7415d6510be3`.
Current evaluator SHA256 is
`6e91afb843dc583c73275c2b68029eb3796a261f2a81b215f39d987a4f265ec7`.
The progress ledger explicitly records the resulting historical v4.8 source-pin
drift rather than bypassing or rewriting the old manifest.

## Clone mechanics checked

The fixed registry is three arms times two seeds, four batches, two modes and
three variants: 144 discarded Adam steps. Seeds match the original protocol.
Parent source/runtime/artifact pins are checked before model/normalizer loads.
Collection is synthetic, restores each saved normalizer and updates only its
in-memory statistics as prescribed. The four recurrent minibatches retain
padding masks and initial recurrent states. Losses use masked sample-standard-
deviation advantage normalization; component sums are checked against total
gradients. First training minibatches intercept installed optimizer steps after
clipping and before mutation, restoring optimizer state and update counters.

All alternatives receive the checkpoint's cloned Adam moments and weight decay.
Actor/entropy-only gradients preserve inactive parameters through `None` grads.
Dropout uses the same registered seed for paired gradient computations.
Measurements restore CPU Torch/NumPy/Python RNG states and policy mode, and
check parent parameter/optimizer digests. Probability and KL responses use the
same fixed batch in eval mode; these are local responses, not generalization or
an intervention-selection result.

Six original focused clone tests passed, then seven passed after the two source
corrections (latest review run: 2.338 seconds). No full deterministic replay was
duplicated by this reviewer; the coordinator handles that execution.

## Independent saved-array reconciliation

The initial `registered_run` has 48 unique expected cells and all three variants,
reports 144 clone steps and zero original steps, and has matching initial
optimizer hashes within every paired cell. All six rollout arrays have shape
`(128, 4)` and rewards exactly equal `+1` for target matches and `-1` otherwise.
All 24 batch masks contain exactly 128 valid rows. Every completion-listed
artifact SHA256 matches. Every row records parent state unchanged. These checks
establish the observed initial topology/arrays, not missing attribution metrics
or a corrected-run replay.

## Reviewed hashes

| File | SHA256 |
|---|---|
| research_access.py | 07512f1f52d86a462fe2d9cc43dcee32cb00d3fd023e2b5b18e69de24e5c2add |
| research/data_use_registry.json | 94b5fd927648a864821bd37f1de995823a820c15e58db2aaa71209bddb1f0f90 |
| tests/test_research_access.py | be723f6374a367f868f069e11c893886a6268c4bf348a27dda1ca9bb5b1d0b78 |
| initial_runner.py / initial runner | ad604968b94e98311aa9bbbf0eedea8bca6148757d152bb485a3e6573c5376a4 |
| corrected frozen_gradient_completion.py | 05d8ad7a0afbc6b92ee63925ef6ef0cdb52d9f4832de89b17ea29301ea68934b |
| tests/test_frozen_gradient_completion.py | af0f2979701b1abdb0eb05c119c504ac8bc0c006a18ca95503db3e96c80f4ea8 |
| revised v4.76 protocol.md | 9864423ca9af6fa5d8652f5d72aedb32a00fe3e6bd3cdda87fbe53a8eac701b0 |

Current corrected source/tests/protocol intentionally differ from the initial
run manifest. The coordinator preserved that manifest and the original runner;
the initial output must not be silently re-labeled as the corrected receipt.
Task 3 is outside this review and requires a separate source review before launch.

## Final Task 2 source follow-up

The remaining findings 3 and 4 are closed in source. `validate_rollout` now
checks all six saved `(128, 4)` action/target/reward endpoints, valid classes and
exact reward alignment during both run and verification. Verification explicitly
requires 128 valid mask rows per minibatch. The added inactive-Adam test starts
both parameters with nonzero moments and weight decay, excludes one parameter
from the successor step, and checks its zero displacement and unchanged parent
state. All nine focused Task 2 tests passed independently in 2.282 seconds.

Final reviewed source SHA256:
`2c33262771a289d2f010376cff1a063dba75ad37cbffa40b5b8e204796ed8549`.
Final tests SHA256:
`714504e4399b47ac4a6fb9d909cdea6750e66a03bb1d9910856db63f927ea594`.
Final protocol SHA256:
`b4b442ac0fc22e011c0a161744b99f537c01d364412ec87abfcfb3032b00a1b9`.

The CLI now selects `accepted_run`; initial and intermediate run sources and
outputs remain preserved. No important source finding remains in this scoped
Task 2 review. Accepted-run numerical replay and its saved-artifact receipt are
still the coordinator's required completion work; this follow-up does not claim
that those executing checks have completed.

On 2026-10-08 the accepted-run receipt was inspected: 48 verified cells,
144 replayed discarded clones, 32 matching artifact hashes and no market rows
read. Independent hash and topology reconciliation confirmed all 32 hashes and
48 unique expected cell keys. The numerical replay itself was executed by the
coordinator, not duplicated by this reviewer.
