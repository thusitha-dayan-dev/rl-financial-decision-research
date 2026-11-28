# Original frozen-gradient question completed

Completed2026-10-08. The accepted run evaluates all six original v4.33 pairs,
four recurrent minibatches each, two modes and three cloned Adam variants:
48 batch/mode cells and144 discarded successor steps. The original models and
their optimizer states receive zero updates. No market rows were used.

`accepted_run` is the accepted evidence. Its deterministic replay reproduced
all48 cells/144 clones and32 output hashes. Six synthetic rollout endpoints
(128x4) and every128-valid-row minibatch are enforced. Gradient sum maximum
absolute error6.706e-8; installed clipped-gradient maximum error2.005e-6 within
the declared absolute/relative comparison tolerance. Original weights, moments,
normalizer files and all parent source/runtime pins remain matched.

## Findings

| Arm | Mode | Median full/clipped displacement | Full/unclipped | Actor+entropy/clipped |
|---|---|---:|---:|---:|
| Custom signal | eval | .00972795 | .01138484 | .00889806 |
| Custom signal | train | .00973511 | .01131088 | .00888836 |
| Flat signal | eval/train | .00970179 | .01010812 | .00873620 |
| Custom null | eval | .01011469 | .01045909 | .00940976 |
| Custom null | train | .01024604 | .01053215 | .00940227 |

These are total parameter L2 displacements, not accuracy, profit or independent
causal effects. Clipping changes the successor, but unclipped gradients do not
produce displacement inversely proportional to the clip factor. Existing Adam
moments/weight decay matter. Actor-only excludes critic gradients but does not
erase historical optimizer moments on participating parameters.

Local mean sampled-action probability responses are tiny and mixed; for custom
signal eval they are approximately-9e-8,+3e-7,+3.6e-7 respectively. These refer
to actions sampled in the frozen rollout, not necessarily correct cue actions.
Thus they cannot rank useful learning or justify disabling clipping/critic loss.
The next registered study measures actual signal learning over a bounded curve;
it preserves the old hyperparameters rather than selecting from these numbers.

## Corrections and verification scope

The initial run omitted required component/group norms and shared actor/critic
cosine in saved output; its verifier lacked exact unique topology checks. A
second review required explicit rollout endpoints/rewards and128-row mask checks.
New regression tests reproduced missing behavior and passed after correction.
The original and intermediate outputs/runners are retained; their old manifests
are not relabeled or overwritten. Repeating the same fixed inputs for report/
verification repairs is disclosed, not counted as independent experiments.

Nine focused tests pass. Independent source and initial-artifact review plus
final source/accepted-hash follow-up are in
[the review receipt](../version4.75_research_access/code_review.md).
The primary agent performed the full deterministic replay; the independent
reviewer did not repeat model inference. Full project suite status is recorded
with the subsequent learning gate. This closes the original v4.34 protocol's
finite question; it does not prove all optimizer questions resolved.

Verify accepted synthetic outputs only:

```powershell
python experiments/frozen_gradient_completion.py verify
```

This command discards144 replay clones; it does not train a trading model.
