# Finding and next decision

The failed custom seeds retain substantial readable cue structure throughout
the actor path. They do not turn that structure into equally accurate policy
actions under the frozen PPO-trained decision mapping.

On the new balanced stream, held-out evaluation-mode carry results are:

| Model | Extractor centroid | LSTM centroid | Actor MLP centroid | Actual policy accuracy |
|---|---:|---:|---:|---:|
| Custom42 |99.28%|99.15%|98.63%|98.44%|
| Custom43 |93.95%|93.16%|90.04%|77.93%|
| Custom44 |96.94%|97.07%|95.05%|81.45%|
| Flat42 |100.00%|100.00%|100.00%|100.00%|
| Flat43 |100.00%|100.00%|100.00%|100.00%|
| Flat44 |100.00%|99.87%|99.80%|99.74%|

A readout-versus-policy gap remains at the actor MLP representation for the
failed custom seeds: approximately12.11 and13.61 percentage
points. A centroid rule has direct label information in its reference half;
the PPO policy did not train on that objective. This localizes a descriptive
readout mismatch, not a faulty Linear implementation or a causal proof that
only the output head needs repair. Custom extractor discrimination is also
weaker than flat, so the whole difference cannot be assigned to that last layer.
Centroid accuracy neither measures all information nor tests market features.

## Checks that ruled out simple explanations in this fixture

- All normalized cues were present and recoverable. No action mask is used
  in this fixture; the class shortfall is not an unavailable action.
- Resetting recurrent state every step made custom43/44 policy accuracy worse
  (73.50%/75.46%). Erroneous accumulated memory is not supported as the simple
  cause; this does not verify every production recurrent-state path.
- Four fixed training-mode dropout traces did not restore strong cue learning.
  Evaluation dropout was already disabled. These traces measure frozen-weight
  sensitivity, not the effect of retraining without dropout. Prior v4.37
  dropout-off fitting also had mixed signs.
- Shuffled-label readout controls reached at most34.64%, below45%. Class
  balance and independent reference/scoring episodes were enforced. Model,
  optimizer, normalizer and parent artifacts stayed unchanged.

## Decision

No specific production code defect or single-variable training correction is
established by this diagnostic. Do not replace the action head with the centroid
rule, add layers, reset live state every step, disable dropout, remove critic
loss or extend training based only on these numbers.

The immediate-cue path now has a reliable flat recurrent reference and a
documented custom learning/reliability limitation. The best next milestone is
to specify the production-shaped sparse/delayed economic positive control using
that flat reference. It must include known causal opportunity cues, no-signal
and no-trade controls, literal fee/funding ledgers, realistic action persistence
and terminal/truncation semantics, before spending another market-training
budget. Use the user's maker2/taker5bps rates in new economic fixtures, while
preserving the original rates of historical results.

That follow-up is not implemented or launched here. An optional deeper custom
optimization intervention needs its own specific hypothesis and fixed protocol;
the current readout gap alone does not justify another sweep. This follows the
previous boundary's instruction to retain the flat reference if no causal
custom correction emerges.

Profitable trading remains unproven. Missing real-market predictive information,
execution costs, sparse/delayed credit and chronological generalization remain
separate questions. This synthetic result does not explain all negative PnL.
