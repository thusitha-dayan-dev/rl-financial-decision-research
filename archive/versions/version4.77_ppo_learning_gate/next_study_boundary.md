# Next study boundary after the immediate-cue gate

This is a decision boundary, not an implemented or launched training command.
Read the final results and independent receipt in this folder before applying it.

## What the failed custom seeds show

Custom seed43 ends at78.204% accuracy and69.798% correct-target probability;
seed44 ends at80.914% and71.654%. Both fail the original90%/80% gate.
Their normalized cue oracle is100%. Seed42 passes both thresholds.
This is evidence of seed-dependent learning at this fixed budget, not proof
that the custom representation cannot encode the cue or that PPO is broken.

The saved confusion matrices localize the endpoint symptom: seed43 correctly
classifies1887/5438 cue1 examples; seed44 correctly classifies2341/5451 cue2
examples. The weaker class is different between seeds. These synthetic classes
are not market LONG/SHORT profitability estimates. All classes remain in the
observations and evaluation; do not relabel the symptom as an unavailable action.

Custom and flat share the recurrent/head recipe and within-seed observation
streams, but differ in extractor, parameter count and initialization draws.
A comparator gap therefore does not isolate dropout, depth, gating or critic
interference as its cause. Three seeds implement the registered engineering
screen, not a population reliability estimate.

## Evidence that constrains the next choice

- v4.37 demonstrated substantial custom discrimination under direct labels.
  Its confidence gate failed and dropout-off PPO had mixed signs. A hard
  disconnected representation is not established; another blind dropout sweep
  is not justified.
- v4.76 completed the original48-cell/144-clone attribution. Adam displacement
  and sampled-action probability responses cannot choose a useful learning
  change; sampled actions were not necessarily correct cue actions.
- v4.77 adds a longer, explicitly bounded learning curve with separate accuracy
  and correct-target probability gates. Do not erase its failed seeds by choosing
  the best checkpoint, extending its endpoint, or changing its thresholds.

## Recommended next scope

If the completed verified flat arm passes all seeds and null controls remain
valid, follow the recovery plan's custom-specific branch. The next question is:
why do some custom policies fail to separate one cue class at the declared
endpoint while the flat recurrent comparator does?

Start with a separately registered, frozen-checkpoint diagnostic on all six
signal endpoints. Use balanced synthetic cues and fixed nuisance/recurrent
state sequences, inspect class-specific correct-target probabilities through
the feature/recurrent/action path, and distinguish evaluation-mode behavior
from training-mode stochasticity. Preserve checkpoint/normalizer/Adam state;
any cloned update must measure changes in **correct-target** probability on a
separate fixed observation stream, not merely the sampled-action probability.
Freeze sample counts, seeds, clone count, numerical checks and active-time cap
before execution. No fitting, sweep or checkpoint selection is part of this
written boundary; the diagnostic needs its own executable protocol and review.

Only a reproducible, localized failure should motivate a one-variable correction
and a fresh controlled comparison. If no such mechanism is identified, record
that limit and use the passed flat recipe as the reference when separately
designing the sparse/delayed economic control. Do not keep cycling through
optimizer settings to force the custom model to pass.

A successful synthetic control still needs production-shaped delayed/sparse
learning, realistic maker2/taker5bps costs and chronological development evidence.
Neither this gate nor a future isolated correction authorizes production2M
training, protected confirmation, collector restart or live orders. The central
profitable-model objective remains unresolved.

For the completed v4.77 artifacts, the only prepared command is verification:

```powershell
python experiments/ppo_learning_gate.py verify
```

It does not train a model. No user-run training command is currently required.
