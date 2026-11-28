# Bounded synthetic extractor isolation (registered before results)

Purpose: distinguish inability to represent an easy cue from difficulty learning
it under the v4.33 PPO objective, and isolate the effect of extractor dropout.
This is diagnostic code, not a proposed trading policy or profitability test.

First reproduce custom PPO baseline for seeds 42 and 43, then paired custom
dropout=0 for each seed. Exactly 16,384 transitions/cell; every setting and cue
environment comes from the pinned v4.33 harness. Dropout p is the sole initial
intervention: same parameters, architecture, normalizer and exogenous cue stream.
Stochastic training/action trajectories can diverge after dropout is disabled.
Require baseline saved predictions to reproduce v4.33, and equal within-seed
initial weight hashes and final normalized evaluation-observation hashes.

Separately fit fresh custom and flat recurrent actors with direct cue labels,
both seeds, using 4,096 generated training observations (128 complete episodes
of length 32). Fit normalization only on that training stream, then freeze it.
Use 256 Adam updates, 4 whole episodes (128 observations) per update, learning
rate 3e-5, weight decay 1e-4, max gradient norm .5, original custom dropout .2.
This intentionally replaces PPO/reward/critic/entropy with cross-entropy and
provides all correct labels. It tests actor-path capacity and gradient flow;
it is not an equal-information or equal-compute comparison against PPO.
Actor recurrent history and episode boundaries are preserved during fitting.
Do not update critic-exclusive parameters; save trained state and normalizer.

Evaluation is the parent's frozen 6,144-transition stream (distinct from both
training streams), using full recurrent history/reset handling. Save accuracy,
probability of the correct action, entropy, sampled-policy expected immediate
reward (2*p_correct-1), predictions and probabilities. These reused synthetic
evaluation seeds make this an exploratory mechanism test, not an independent
confirmatory estimate. Never use any held-out market data.

Operational interpretation fixed in advance: supervised >=90% accuracy and
>=.8 correct-action probability in both seeds supports representational ability
under direct labels. For dropout, >=10 percentage-point accuracy gain and >=.02
correct-action-probability gain in both seeds is a material signal to investigate;
anything weaker/mixed does not justify a production dropout change. Two seeds
are descriptive, not a statistical power claim. Report every result regardless.
No adaptive budgets, seed selection, hyperparameter search or 2M training.

Pin source/runtime/parent completion, preserve all parent artifacts, verify
saved models and normalizers by reloading and reproducing arrays, hash outputs.
Single run lock; one CPU thread; five-hour/20-minute ActiveBreaks if necessary.
No collector changes, external orders, market data or production source edits.
