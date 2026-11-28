# Entry learning is present, but this probe does not identify a complete fix

The registered diagnostic covered all twelve final checkpoints: signal/null
and three seeds from the original entropy0.03 and entropy0.0 studies. Each used
one new512transition rollout with frozen saved normalization and loaded Adam
state, eight entry opportunities and four recurrent minibatches. Original
policies and optimizers were not updated. Three independent single-step variants
per minibatch were discarded, not applied as a sequential training epoch.

## What the measurements show

For all six signal checkpoint cells, the sampled correct decisions have positive
mean normalized advantages and incorrect decisions negative means. For the
baseline seeds42/43/44 these are approximately +0.468/-2.975, +1.936/-3.451 and
+0.763/-4.249. With entropy0.0 they are +0.580/-2.906, +1.192/-3.623 and
+0.763/-4.249. That argues against an entirely missing or globally reversed
entry learning signal in these fresh rollouts. Only eight opportunities occur
per cell; these means do not prove every cue/action has correct credit assignment.
Several groups are empty, and null arms can show local outcome-based advantage
separation even though their visible cues do not predict outcomes.

Entry rows are8/512=1.5625%of each rollout. Non-entry policy gradient norm is
larger than entry policy gradient norm in41of48minibatches, using the same
all-valid-row denominator. This establishes a substantial contribution from
actions that cannot enter trades. Norm size alone does not prove that component
is harmful: gradient direction, Adam memory, shared recurrent parameters and
longer-run effects matter. Component Gram matrices are retained for that reason.
Their entry/non-entry cosine is negative in19of48batches and positive in29;
the non-entry contribution is not uniformly opposed to the entry contribution.

All six signal cells show a small positive mean local correct-class probability
change for the full discarded update, about +0.00617to+0.01311percentage points.
Removing the value component increases those local changes slightly in all six,
but the entry-policy-plus-entropy variant is mixed and is not consistently best.
No variant is selected as a production repair from these local measurements.
All six null cells also show positive full-update local changes; the zero-entropy
null seed43 change is +0.02619percentage points, larger than the signal changes.
Local advantage separation and probability movement therefore do not establish
predictive feature learning or out-of-rollout improvement.

There is no direct actor value-gradient contribution in this flat network's
separate actor/critic paths. Global gradient clipping activates in16of48batches,
so value gradients can still affect actor updates through the shared clip scale.
Loaded Adam momentum/weight decay also matters: even a zero current gradient
can move active parameters. Removing value gradients is not equivalent to
removing all optimizer-history effects. The audit's float32 precision limits
must be kept separate from these structural observations; see review.md.

No valid-row PPO clipping or target-KL stop occurs in these initial frozen
minibatches; maximum valid-row ratio deviation from1is3.58e-7. That is expected
when comparing a policy with its freshly collected rollout. It does not rule
out clipping or KL stops in later sequential epochs, which this probe does not
reconstruct. Padded-row ratios are excluded from all such conclusions.

## Decision and next comparison

Do not claim a reward-function repair, increase network layers, or start a2Mrun.
The entry signal exists, while useful decisions are sparse and non-entry policy
terms contribute appreciable gradients. The narrow next candidate is a separately
registered comparison that excludes non-entry rows from the ACTOR surrogate
only. Preserve all-row advantage normalization and the original all-valid-row
denominator, critic loss, entropy coefficient, optimizer, environment and fixed
step budget. This isolates removing that policy contribution without also
reweighting rare entries, masking actions or changing advantage statistics.

Use the original entropy0.03 bridge as the pinned baseline, all three signal/null
seeds, matched initial weights and exogenous paths, and the unchanged success
gate. Keep recurrent padding and entry-row mapping explicit. Require the same
model/normalizer, replay and independent verification checks. Null controls and
missed signals must be reported; no favorable-seed selection. This proposal is
a causal test of one learning-design hypothesis, not a demonstrated solution.

If it fails, keep the result and reconsider decision-time sampling/credit
assignment with a separately specified protocol; do not automatically combine
more interventions. No new training comparison is launched here. These are
synthetic learning checks, not evidence of BTC profitability or absence of all
production bugs.

See [tables](README.md), [protocol](protocol.md) and [review closure](review.md).
