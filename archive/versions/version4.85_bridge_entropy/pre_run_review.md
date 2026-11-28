# Independent pre-run review

Reviewed 2026-10-08. No blocking finding in the registered implementation.
This is permission to proceed within the already approved protocol, not a
numeric success receipt. No v4.85 fit, evaluation, replay, or numeric audit was
executed by the reviewer. Existing experiment code and prior pinned evidence
were not edited.

The review inspected the final five-test source, protocol, runner, and relevant
v4.83 bridge, v4.84 decision, and active-budget functions. The coordinator
reported five focused tests passed in 2.961 seconds and the full suite of 473
tests passed in 54.031 seconds. Those runs were not independently repeated.
The independent audit helper passed Python AST syntax validation without
executing the helper or reading new study results.

## Scope checked

- The treatment recipe deep-copies the pinned baseline and changes only
  `ent_coef` from 0.03 to 0.0. The architecture, optimizer settings, environment
  count, rollout/minibatch/epoch recipe, target KL, normalizer setup, fixture,
  observation, action space, reward, and fixed 65,536-transition endpoint are
  inherited unchanged. The constructor test covers equal initial policy
  weights, observation RMS, and optimizer defaults. Adaptive KL stopping can
  change Adam step counts; that is an outcome of the entropy intervention.
- Prior source/artifact chains and independent receipts are checked before
  fitting. All six frozen final model/normalizer pairs are reloaded and all
  twelve original evaluation arrays and summaries must reproduce exactly.
  Each treatment fit requires the parent's initial weight digest and twelve
  total exact zero arrays and summaries. Each training path digest must match
  its parent's, which also preserves the already verified arm pairing.
- Six new final pairs are saved and twelve final streams must reproduce after
  reload. The unchanged original deterministic and sampled path families feed
  the original gate. Matched diagnostic modes both use the original
  deterministic roots; those diagnostics do not replace the gate streams.
- The expected set contains exactly 48 new NPZ streams: twelve baseline
  replays, twelve treatment zero, twelve treatment final, and twelve matched
  decision streams. The runner reconciles saved arrays and causally replays
  all 48 in fresh generated environments. This is same-implementation replay.
- Completion pins cover the exact expected output artifacts; manifest pins
  include new source/tests/protocol, prior completion and independent receipts,
  and inherited source/runtime/recipe chains. Source pins are checked again
  before completion. Existing output is rejected rather than overwritten or
  resumed. The active budget starts before baseline verification and checks
  evaluation, training, optimizer, diagnostic, replay, and completion boundaries.

## Independent numeric audit prepared

`scratch/v485_independent_review.py` is ready for execution only after registered
completion and coordinator authorization. It independently reconciles the 48
new streams, the 18 reused references, all twelve frozen matched baselines,
exact baseline and zero arrays, original gate/deltas, initial and training path
hash pairing, six model/normalizer pair hashes, and ZIP JSON endpoint/entropy
metadata. It also reconciles generated cue classes, saved probability domains
and action selection, per-class probabilities/entropy/error measures, and
economic block costs against saved v4.84 baselines. It emits all twelve matched
baseline/treatment/delta records in its exclusive receipt.

Only inspected pure numeric helpers from the independently authored v4.83 and
v4.84 audits are reused; their source SHA-256 values are fixed in the helper.
The old integrity helper invokes a read-only parent integrity verifier, and
the new runner is imported solely to recompute its pin tree. No main
summarize/evaluate/replay function, model load, inference, or environment step
is invoked by the numeric audit. Its time is added to the maximum of registered
status/result active time, and receipt creation requires the combined total
to remain below 7,200 seconds. Receipt creation is exclusive and cannot overwrite.

The runner's completion alone is not the final independent review. The
coordinator must execute this prepared audit after completion and include its
matched comparisons when reporting the study.

## Limits

Saved-ledger identities and same-implementation replay do not establish an
independent OHLC-to-execution/cost reconstruction. The audit checks pair
digests and ZIP metadata rather than deserializing tensors. It does not rerun
policy inference or reconstruct observations. Identical exogenous paths can
have different account and recurrent histories. This tests the total synthetic
training-recipe effect, not an isolated entropy-gradient component or market
profitability. These limits are explicit in the prepared receipt.

## Reviewed SHA-256 values

| File | SHA-256 |
| --- | --- |
| experiments/bridge_entropy.py | a1314e5ab4c99e121dc65c4ff9df47449d5b9acbb4d62b3dd14853b9960078c6 |
| tests/test_bridge_entropy.py | 1ad30b1054008eac4aad440ef36845c840d3ba9b391ef40d3c60fa85b07488c4 |
| versions/version4.85_bridge_entropy/protocol.md | 0fd77b5a3467cc209a9cbd75b09d2e3061144f0eb249a43298986484a308c33d |
| scratch/v485_independent_review.py | a8191bd6c77b04dfb135091a0c654d3ad1a726348d97ab5ebb964f91f3e9b6c4 |
| scratch/v483_independent_review.py | 7dd89f830c92706f791f809436b37193acf5fa19c7834f4dda3acf98b57abf22 |
| scratch/v484_independent_review.py | 358e686cc398f572e0b9dcf6232bb15e97cf1ab8897f00f50e94f10759a68480 |
