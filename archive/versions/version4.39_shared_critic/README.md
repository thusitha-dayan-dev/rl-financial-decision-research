# v4.39 — paired shared-critic gradient isolation

Completed 2026-10-03 local time. Accepted run: `registered_run/`.

## Finding

Blocking the critic gradient into the shared feature extractor slightly
increased the correct-action probability in all four custom-signal comparisons.
The paired gains were +0.00080 to +0.00169 percentage points. They exceeded
the absolute changes in the independent-target control (at most 0.000060 pp).
The flat-extractor controls were exactly unchanged, including final weights
and Adam state. This supports a small local effect of the critic gradient
route under the saved optimizer history and global clipping configuration.

It does not identify a coding bug or explain the negative market results.
Deterministic accuracy decreased in three custom-signal cases and increased
in one. Even after blocking the gradient, custom learning remained much weaker
than flat learning in this diagnostic. No production configuration changed.

## Comparison

All twelve v4.38 frozen rollouts, two variants each. Both variants start from
the same v4.33 weights and Adam state with the same rewards, values, advantages,
minibatches and dropout seed. The intervention detaches features only at the
critic LSTM input. Critic-exclusive learning and the actor/entropy gradient
route remain active. One four-epoch PPO train call per variant, 16 Adam steps.
No additional data collected, no full training run, no market data loaded.

| Model / seed / rollout replica | Blocked minus full correct-action probability (pp) | Blocked minus full accuracy (pp) |
|---|---:|---:|
| Custom signal / 42 / 0 | +0.001693 | -0.08138 |
| Custom signal / 42 / 1 | +0.000802 | -0.19531 |
| Custom signal / 43 / 0 | +0.000897 | -0.03255 |
| Custom signal / 43 / 1 | +0.001454 | +0.19531 |
| Flat signal / both seeds / both replicas | 0 exactly | 0 exactly |
| Custom independent target / all four | -0.000060 to +0.000060 | 0 |

Mean probability increases from the original checkpoint after one train call:

| Model | Full PPO | Critic gradient blocked |
|---|---:|---:|
| Custom signal | +0.00514 pp | +0.00636 pp |
| Flat signal | +0.06868 pp | +0.06868 pp |

These tiny absolute changes are not financial returns. Custom-versus-flat
comparisons involve different parameterizations and training histories; the
paired within-model gradient intervention is the controlled comparison.
Two replicas of each saved seed are not four independent training seeds.

## Interpretation and limits

The result measures the total local effect of removing the shared critic
gradient route, including resulting changes to global clipping and subsequent
gradients. It does not separate those effects. Previous critic contributions
remain in Adam's saved moments; no optimizer state was reset. This one-update
test cannot measure early-training interference or the eventual benefit of
separate actor/critic extractors. It also cannot establish that separating
networks would improve costs-adjusted trading returns.

Do not replace the production architecture or repeat a market 2M batch from
this result. The intervention is confined to the synthetic diagnostic module.

## Verification

- Unit test proved first-forward outputs unchanged; shared critic gradients
  disappeared while actor/entropy and critic-exclusive gradients stayed
  exactly identical. Hook cleanup also tested after an exception.
- Full-PPO variants exactly reproduced all twelve v4.38 updates, including
  final weights, Adam state, metrics and evaluation arrays.
- Both variants preserved minibatch signal summaries and update schedules.
- All four flat-extractor controls matched exactly, not just approximately.
- All24 variants replayed: 384 optimizer steps and 147,456 evaluation
  transitions reproduced, including recurrent state and frozen normalizers.
- Final check verified39 output artifact hashes and the entire parent pin chain.
- Full project suite: **223 tests passed** in10.10 seconds. The two new tests
  were first run before implementation and failed because the module was absent.
- Collector PID30508 remained running, no current error, pinned recipe
  unchanged; three recorded gaps unchanged, last success age3.35 seconds.

Evidence: `summary.json`, `final_verification.json`, `collector_check.json`,
`test_suite.log`, plus the accepted run's per-cell results, evaluation arrays,
manifest and completion hashes. Original models, optimizer artifacts, market
test set, collector sources and earlier experiments were preserved.

## Evidence-supported next question

Before another training comparison, inspect whether the saved shared-extractor
Adam moments change the response to the same current policy gradient. A bounded
one-minibatch replay could compare the existing optimizer state with an explicitly
reset shared-extractor moment state while leaving actor/critic-exclusive state,
learning rate, current gradient, weights and clipping fixed. This would be an
artificial local optimizer diagnostic, not a recommendation to reset Adam in
production. Pre-register its scope and include flat/null controls before running.
It has not been executed in this version. A longer architecture comparison is
not yet justified by the small local effect alone.

Reproduce existing evidence without collecting data or changing parent models:

```powershell
python experiments/shared_critic_probe.py verify
```

The user does not need to run this command; verification has already completed.
