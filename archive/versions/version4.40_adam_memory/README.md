# v4.40 — one-step shared Adam memory isolation

Completed bounded synthetic audit. Accepted run: `registered_run/`.
No new live or historical data, no production model edits, no market test access.

## Finding and decision

Resetting the shared-extractor Adam state increased its parameter displacement
about 2.99–3.61 times on the four custom-signal minibatches, but did not improve
the mean probability of the correct action relative to retaining Adam state.
The paired changes were extremely small and slightly negative under a float64
reduction of the saved probabilities. Flat controls were exactly unchanged.

There is no evidence here that resetting shared Adam memory is a useful fix.
Do not reset production optimizer state or launch a new full training run on
this basis. This is not a newly identified cause of negative trading PnL.
Larger parameter movement did not mean better cue learning.

## Exact intervention

All twelve frozen v4.38 buffers (three arms, two trained seeds, two rollout
replicas). Each pair starts from identical v4.33 weights and Adam state. Use
the first minibatch and dropout RNG of the original PPO update. Run exactly
one ordinary SB3 Adam step after its original full-loss backward and global
gradient clipping. One variant retains all optimizer state; the other deletes
only shared-extractor per-parameter state immediately before that step.

The reset includes both moments AND the step/bias-correction age. It is a
fresh-state intervention, not a clean test of either moment alone. It does
not isolate historical critic contributions from actor contributions. Current
weights, full PPO gradients, clipping, learning rate and exclusive actor/critic
optimizer state are identical within each pair. The first step is followed
by an immediate controlled stop; no second minibatch update is allowed.

Each variant is evaluated on the same frozen 6,144-transition synthetic
stream and parent post-collection normalizer with recurrent state preserved.
Labels are used only in evaluation, never in optimizer computation.

## Paired results

Float64 reduction of the original saved float32 probabilities is shown below.
Values are **percentage points**, not percentage returns or trading PnL.

| Custom signal seed / replica | Fresh minus retained correct-action probability (pp) | Shared displacement multiplier | Accuracy change (pp) |
|---|---:|---:|---:|
| 42 / 0 | -0.00000254 | 3.55 | -0.03255 |
| 42 / 1 | -0.00004518 | 3.61 | +0.03255 |
| 43 / 0 | -0.00000740 | 3.00 | +0.03255 |
| 43 / 1 | -0.00004205 | 2.99 | +0.01628 |

All four flat controls: zero differences in weights, Adam state and evaluation.
Independent-target controls: probability deltas from -0.00001474 to
+0.00001794 pp, accuracy unchanged. Tiny synthetic changes, two training seeds
and fixed reused evaluation streams do not establish statistically reliable
harm or benefit. The negative signs alone are not a new failure mechanism.

The registered float32 mean-difference metric rounded one custom-signal
comparison to zero. Because differences were tiny, a post-result descriptive
precision check computed pairwise correct-action probability differences and
averaged them in float64. No parameters, data, target metric, budgets or cells
changed. This improves reduction precision; it does not convert the model
forward pass to float64 or establish statistical significance.

## Verification

- New unit tests first failed before the implementation existed, then passed.
  They verify only selected state is reset, current gradients and weights stay
  unchanged, exclusive state is retained, and reset/retained step counters
  evolve independently. Empty selection is an exact no-op.
- All24 variants replayed exactly, including final weights, optimizer state,
  output probability arrays and147,456 evaluation transitions.
- Twelve retained-state baselines matched ordinary SB3 first updates without
  the reset/measurement pre-hook, including exact weight and optimizer hashes.
- Exactly one optimizer step per variant; hooks removed after the controlled
  stop. Paired clipped gradients/norms and final exclusive weights/Adam state
  matched exactly. All four flat controls were exact no-ops.
- Full project suite: **225 tests passed**,17.68 seconds.
- Final check verified39 output hashes and the full parent artifact/source
  chain. Parent models and optimizer files remain unchanged.
- Collector PID30508 remained running with no current error. Pinned recipe
  matched, three recorded gaps unchanged; last success age6.04 seconds.

Evidence: `final_verification.json`, `precision_review.json`, `test_suite.log`,
`collector_check.json`, plus the accepted manifest, protocol hash, per-cell
results, probability arrays and completion hashes.

## What this resolves and what it does not

Across v4.37–v4.40, the easy cue is learnable under direct labels, dropout
removal did not give a stable PPO improvement, advantage arithmetic and
optimizer execution were correct on the measured path, blocking the current
shared critic gradient gave only a small local probability benefit, and
resetting shared Adam history did not improve this one-step response.

These checks narrow possible explanations; none demonstrates a profitable
market strategy or eliminates every long-horizon optimization interaction.
The one-step test does not measure earlier training, sustained fresh-optimizer
training or unseen market performance. Do not infer that Adam is universally
irrelevant, or that all reward/environment bugs have been ruled out.

Pause this line of one-step ablations rather than automatically adding more
optimizer changes. Carry these negative/limited findings into the next bounded
market-relevant decision using the existing cost/feature/entry-exit evidence
and collection-quality review. No new live stream or extra24-hour wait was
required for this audit, and no production fix is warranted by its result.

Reproduce saved evidence (already verified; user need not run it):

```powershell
python experiments/adam_memory_probe.py verify
python scratch/v440_precision_review.py
```

Verification performs disposable one-step replays and evaluations, never
updates parent model files or restarts the collector.
