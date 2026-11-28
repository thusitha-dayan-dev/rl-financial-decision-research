# Independent pre-run review

Reviewed 2026-10-08. No blocking finding remains in the registered implementation.
This is a pre-run code review within the approved bounded protocol, not a
numeric success receipt. The reviewer has not executed the registered probe,
read its numeric outputs, or executed the prepared numeric audit. No parent
pinned files or implementation files were edited by the reviewer.

The coordinator reports four focused tests passed in 3.445 seconds, including
fresh-rollout installed-gradient parity, original-state preservation, unused
critic parameters, and a KL-veto case that forbids clone optimizer calls. The
final full suite reportedly passed 477 tests in 61.130 seconds. Those tests were
not repeated by the reviewer. The independent audit helper passed AST syntax
validation without execution.

## Findings resolved before registration

- Evaluated log probabilities, values, and entropy are now saved so the audit
  can recompute all losses from measured inputs without assuming stored old
  values equal evaluated values.
- Observation and return RMS digests are checked immediately before and after
  every minibatch measurement, matching the protocol.
- The actual numerical gradient/Adam helper is now directly source-pinned;
  pinning only its importing module would not detect helper drift.

## Review scope and assessment

The review inspected the runner, focused tests, protocol, installed recurrent
buffer get/sample code, installed RecurrentPPO train code, frozen-gradient
interception/probability helpers, gradient extraction and cloned Adam helper,
bridge fixture, checkpoint loader, and fixed learning recipe.

The row-ID transform correctly maps saved time-major rollout rows through the
buffer's environment-major cyclic split. IDs are padded using the same sequence
partition as the batch; zero is reserved before padding and becomes -1.
Observation and action alignment checks guard against metadata mismatch.
Entry and non-entry surrogate components retain the same all-valid denominator,
and sample-standard-deviation normalization excludes padding. Saved GAE is
reconstructed with actual dones and the final bootstrap; this rollout requires
no terminals and exactly eight decision opportunities.

Each loss component retains the computation graph for gradient extraction.
The component sum is checked against the full gradient and the full clipped
gradient against installed training intercepted before Adam.step. Interception
temporarily disables KL only to obtain the comparison gradient; the actual
discarded variants independently honor the original KL veto. Interception
restores optimizer state, existing parameter gradients, epoch/KL settings and
update count. This pinned recipe uses constant learning rate 3e-5, so restoring
the original optimizer before clone updates preserves the intended learning
rate. No learning-rate schedule change is inferred from resetting the collection
timestep counter.

Adam clones inherit optimizer state and defaults, including momentum and weight
decay. Each variant starts independently from the same parent state and applies
global clipping to its selected gradient. None gradients remain None for
unconnected critic parameters. Actor parameters with zero gradients can still
move through Adam memory or weight decay; this is an intended saved-optimizer
step, not pure gradient descent. The actor/critic partition is valid for the
pinned flat extractor and separate actor/critic LSTMs. Disjoint gradients do
not eliminate coupling through global clipping. Actor-only displacement and
same-context probabilities directly quantify the relevant local effect.

The collector freezes both RMS states while retaining reward normalization.
Original policy/Adam and RMS preservation checks surround collection and
measurements. Parents are loaded read-only; clone weights are discarded.
The registered topology is 12 checkpoints, 48 recurrent minibatches and 144
variant records. Actual cloned steps may be fewer if KL vetoes occur. Sources,
tests, protocol, recurrent runtime sources, numerical helper and both parent
completion chains are pinned. Existing output is rejected rather than retried
or overwritten. Combined registered work and numeric audit must remain below
1,800 active seconds; the independent receipt enforces the combined accounting.

## Independent audit prepared

`scratch/v486_independent_review.py` is prepared and syntax-checked. It must run
only after coordinator confirmation of registered completion. It independently
reconstructs GAE, reward scaling, masked advantage normalization, deterministic
sequence row/padding layout, generated truth/visible classes, component losses,
ratios/KL, Gram/norm consistency, class statistics and probability-delta summaries.
It checks all 12/48/144 records, recursively checks pinned source and completion
hashes, and deserializes checkpoint policy/Adam tensors only to independently
match the recorded original-state digest. It does not construct models, infer
probabilities, perform autograd, step environments, or call main summarizers.
Receipt creation is exclusive and adds its runtime to the registered receipt's
active time. This helper is not a success receipt until actually executed.

## Scientific limits

Only eight decisions per checkpoint and one fresh rollout are observed. Empty
groups remain explicit. Shared exogenous paths do not imply equal account or
action histories. Saved recurrent states define teacher-forced minibatch
contexts; they are not regenerated after a discarded update. These independent
single steps are not a sequential epoch or evidence of whole-episode improvement.
Full gradient vectors are not saved, so Gram arithmetic cannot substitute for
independent autograd; installed-train interception is the primary gradient
crosscheck. The saved-only audit does not independently regenerate Adam updates,
intermediate recurrent states, or after-update probabilities. No market,
profitability, or automatic next-training decision follows from this probe.

## Reviewed SHA-256 values

| File | SHA-256 |
| --- | --- |
| experiments/entry_updates.py | 5a5d215026ac94a5b9e93b2767f050e8de842ce95681f6e098b1a04d81d0827c |
| tests/test_entry_updates.py | 86d9fd4e7d9aaceb4f73fa1cb56eeab52afa7cbd2369322814df2ec0ba11a0a3 |
| versions/version4.86_entry_updates/protocol.md | 803ab4daeca932e6a35e83351f3b1a8c4633fbfac3462f45889f601e28f53dad |
| experiments/frozen_gradient_completion.py | 2c33262771a289d2f010376cff1a063dba75ad37cbffa40b5b8e204796ed8549 |
| experiments/ppo_gradient_attribution.py | 406ae1bba7cff93c5de3ef98cd0451bb06e47f334d7cfafe961012c81a023ed3 |
| scratch/v486_independent_review.py | 98ca302feca544f7236412ed0db988b2b7ed36cf112d7188f5c6c49446b939f6 |
