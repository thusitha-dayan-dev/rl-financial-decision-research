# v4.37 — custom extractor learning isolation

Completed bounded synthetic probe, 2026-10-03 local time. Accepted artifacts:
`registered_run/`. No production network, PPO setting, collector source or
market dataset changed. These models are synthetic diagnostics, not trading
models. The recorded protocol was fixed before fitting any cell.

## Finding and decision

The custom actor can learn substantial cue discrimination when supplied direct
labels. In this fixed short supervised probe it outperformed the flat actor in
both seeds, reversing their ranking under PPO. This argues against a hard
representational or disconnected-gradient failure on this input path. It does
not isolate a PPO bug: the training objective and information supplied differ.

Disabling dropout did not consistently improve PPO: deterministic accuracy
changed by -6.17 percentage points for seed42 and +5.08 for seed43, while the
correct-action probabilities changed by only -0.0174 and +0.0606 percentage
points respectively. The registered material-improvement screen failed.
Do not change production dropout based on these results. The earlier v4.8
market-data comparison also failed to establish a profitable dropout-off model.

The supervised confidence screen also failed for both architectures. Custom
seed43 stayed below 90% accuracy; all supervised correct-action probabilities
were below the registered .8 threshold. Therefore this is evidence of learning,
not a passed high-confidence positive control. There is no newly confirmed
performance bug here, and the original negative trading PnL is not explained.

## All results

Each PPO cell: exactly 16,384 transitions, same v4.33 settings and exogenous cue
stream. Each supervised cell: 4,096 training observations, 256 updates of 128
observations (32,768 sample presentations), original learning rate and dropout.
All evaluations: 6,144 synthetic transitions with recurrent state and episode
resets, frozen normalizers, no fitted evaluation observations.

| Objective | Extractor | Dropout | Seed | Accuracy | Mean correct-action probability | Mean entropy |
|---|---|---:|---:|---:|---:|---:|
| PPO | Custom | .2 | 42 | 38.96% | 33.512% | 1.09849 |
| PPO | Custom | 0 | 42 | 32.80% | 33.494% | 1.09837 |
| Direct labels | Custom | .2 | 42 | 97.41% | 47.521% | 1.03612 |
| Direct labels | Flat | none | 42 | 88.40% | 35.970% | 1.09607 |
| PPO | Custom | .2 | 43 | 36.38% | 33.547% | 1.09798 |
| PPO | Custom | 0 | 43 | 41.46% | 33.607% | 1.09838 |
| Direct labels | Custom | .2 | 43 | 88.59% | 47.731% | 1.01982 |
| Direct labels | Flat | none | 43 | 83.53% | 36.123% | 1.09547 |

For reference, v4.33 flat PPO accuracies were 61.36% and 75.24%, but its
correct-action probabilities were only about 34.30% and 34.48%. Those are
preserved parent results, not newly trained flat-PPO cells in this version.
The machine-readable flat supervised name contains `drop0.2` because the common
constructor argument is retained; the flat policy has zero dropout modules.

Chance correct-action probability is 1/3 and maximum categorical entropy is
ln(3). Argmax can become accurate while a sampled policy remains diffuse.
Even supervised custom has negative expected immediate sampled reward under
this artificial +1/-1 payoff (approximately -.050 and -.045). This is not a
financial return and must not be reported as trading profitability.

## Verification

- Eight model/normalizer pairs reloaded, all 49,152 final evaluation transitions
  and probability arrays reproduced exactly; 48 artifact hashes checked.
- Both dropout=.2 PPO baselines reproduced the original v4.33 predictions and
  summary metrics exactly. Original source/runtime and completion pins matched.
- Dropout pairs used identical initial weights and identical normalized
  evaluation observations; saved dropout settings independently rechecked.
- Direct-label training arrays regenerated from training seeds exactly. Custom
  and flat saw identical within-seed data and normalized evaluation inputs.
- Whole-sequence supervised loss matched independent time-step recurrent
  evaluation. Critic-exclusive saved parameters matched initialization exactly.
- Unit-test RED: the new probe module did not yet exist. After implementation,
  four focused tests passed, followed by all 217 project tests (9.16 seconds).
- Collector PID30508 remained running, no current error, latest success age
  2.49 seconds at the final check. Collector recipe matched its pinned manifest.
  Three already-recorded collection gaps remained three.

See `review.json`, `collector_check.json`, `test_suite.log`, and the accepted
run's manifest, protocol hashes, results, completion and verification artifacts.
No training intervention was promoted to the production configuration.

## What remains unresolved / next diagnostic

The custom/flat ranking depends on the learning setup in these probes. Direct
labels simultaneously remove sampled-action credit assignment, return targets,
critic gradients and entropy loss, so it cannot identify which component causes
the weak PPO response. The shorter budgets, two seeds, reused synthetic eval
seeds and artificial rewards further limit generalization.

The next useful bounded question is whether PPO advantage estimation dilutes
the current cue's immediate reward signal. Start by measuring the action/target
reward association versus the computed advantages on fixed saved rollouts,
alongside actual actor parameter/probability changes. If an intervention is
warranted, pre-register a one-variable immediate-credit comparison with reward
normalization held fixed. Do not change gamma, critic weight, normalization and
learning rate together, and do not launch another market 2M run from this result.
This follow-up is a proposed next diagnostic, not a completed experiment.

Recheck the saved experiment without training:

```powershell
python experiments/extractor_learning_probe.py verify
python scratch/v437_learning_review.py
```

The `run` command refuses to overwrite the accepted output. New runs must use
a distinct `--out` path and retain the fixed protocol; no rerun is needed now.
