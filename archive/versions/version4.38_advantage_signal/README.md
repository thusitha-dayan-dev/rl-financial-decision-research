# v4.38 — reward-to-advantage and actual PPO update audit

Completed 2026-10-03 local time. Accepted run: `registered_run/`.

## Conclusion

No reward-sign, GAE arithmetic, episode-boundary or stopped-optimizer bug was
found in this synthetic probe. Correct actions retained a positive association
with the advantages PPO used. Actual updates changed actor parameters and
slightly increased correct-action probability in all eight signal-model cases.
The custom policy's response was much smaller than the flat policy's response.

This narrows the investigation but does not establish a cause of the negative
market PnL. In particular, the flat policy's advantages had a *weaker* correct-
action correlation while its probability improvement was larger. Consequently,
"custom PPO fails because its advantages lose more signal" is not supported
by these saved checkpoints. No production settings were changed.

## Scope and method

All six v4.33 models: custom_signal, flat_signal, custom_null, seeds42 and43.
Two fresh 512-transition synthetic rollouts per saved model, each independently
starting from its original weights and Adam state. Total collected: 6,144
synthetic transitions. Each disposable copy received one ordinary SB3 PPO
training call: four epochs, 16 optimizer steps, unchanged dropout, reward
normalization, entropy, critic weight, clipping and learning rate.

The saved model files were never updated. Labels were used to measure the
learning signal, never passed to PPO's loss. Before and after were evaluated
on identical 6,144-transition synthetic streams with the same frozen
post-collection normalizer and proper recurrent state/episode resets.

## Results

Ranges cover two seeds x two rollout replicas per arm. A probability change
below is in **percentage points**, not percent return or trading PnL.

| Arm | Raw GAE/outcome correlation | Actual minibatch-centered correlation | Correct-action probability change after one update call |
|---|---:|---:|---:|
| Custom + signal | .278 to .347 | .272 to .349 | +.00308 to +.00824 pp |
| Flat + signal | .164 to .264 | .159 to .257 | +.05318 to +.08139 pp |
| Custom + independent target | .308 to .386 | .312 to .378 | +.00042 to +.00416 pp |

Custom signal's mean probability increase was .00514 percentage points;
flat signal's was .06868. These are local responses at differently trained,
differently parameterized checkpoints, not a controlled causal effect of a
specific architecture component. Some custom signal changes overlap the null
changes. Small positive null changes on a fixed finite evaluation stream do
not show that independent hidden targets can be predicted. Rollout replicas
are not extra independent training seeds, and no significance claim is made.

The minibatch-centered advantages were negative for about 29–37% of correct
custom-signal actions and positive for about 40–43% of incorrect ones. Flat
had more such samples. This is compatible with noisy multi-step credit and
baseline subtraction; reward sign and advantage sign need not match for each
sample. Centered minibatch summaries contain repeated sample presentations
across four epochs; they are not 2,048 unique transitions.

An arithmetic-only gamma=0 counterfactual, using the same normalized rewards
and saved values, gave correlations .283–.417 for custom signal and .725–.763
for flat signal. It did not improve every custom sample. This does not justify
setting market gamma to zero or claiming an immediate-credit intervention
would fix custom learning; no model was trained with the counterfactual.

All actor-exclusive parameter displacement norms were nonzero. A large
gradient clipping factor or a small probability response cannot be interpreted
as frozen Adam weights. Parameter-space norms across architectures also have
different dimensions and do not directly measure useful learning.

## Verification

- Independent float64 GAE reconstruction matched stored SB3 advantages;
  largest absolute error 1.047e-6. Returns equaled advantages plus values.
- All reward/target identities, normalized reward signs and episode boundary
  relationships matched, with terminal bootstrap correctly masked.
- Twelve frozen-buffer updates replayed exactly from the original model and
  Adam state: 192 optimizer steps, exact final parameter and optimizer hashes,
  and 147,456 before/after evaluation transitions reproduced.
- 75 output artifact hashes and all parent source/runtime/artifact pins checked.
- Separate replay **without measurement hooks** matched all twelve final
  parameter and optimizer states, ruling out observer-induced update changes.
- Four new tests passed after their initial missing-module failure. Full suite:
  **221 tests passed** in 10.05 seconds. The arithmetic tests explicitly exercise
  terminal isolation, gamma=0, sign reversal and malformed shapes.
- Collector PID30508 still running, no current error, pinned recipe unchanged,
  three recorded gaps unchanged. Last success age .71 seconds at final check.

Evidence: `registered_run/results.json`, `summary.json`,
`verification_replay.log`, `plain_update_check.json`, `test_suite.log`,
`collector_check.json` and the frozen protocol/manifest. The `.pkl` buffers
are locally generated audit artifacts; replay verifies their hashes first.

## Next diagnostic, not yet executed

The next focused question is what happens **after** a useful policy signal
reaches the custom model: shared-extractor critic gradients, optimizer history,
or policy sensitivity to parameter changes. A defensible next probe would use
the same frozen minibatches, same initial weights/Adam state and fixed
advantages, comparing the full loss with one explicitly isolated loss
contribution. This avoids changing credit estimation, normalization and
architecture together. Pre-register it before examining intervention results.
Neither a production architecture rewrite nor another market 2M run is
justified by this local audit alone.

No market training/validation/test set was loaded; no live data was required.
This does not exercise trading environment accounting, sparse entries, delayed
trade exits or financial profitability.

Reproduce without collecting any further data:

```powershell
python experiments/advantage_signal_probe.py verify
python scratch/v438_plain_update_check.py
```

Verification replays short disposable optimizer updates; it never updates
parent model files. No command needs to be run by the user now.
