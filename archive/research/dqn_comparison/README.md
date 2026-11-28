# Recurrent Double DQN on the delayed candle cue

Train three independent learners on the signal fixture with seeds 42, 43 and 44. The question is whether sequence replay and chosen-action returns suffice to learn WAIT and the profitable direction on new synthetic charts. This is a learner check. Different inputs and feedback timing preclude attributing a difference from the earlier PPO endpoints to the algorithm alone.

Use the eight pre-decision closes and the archived base-cost action payoffs from the earlier mixed-candle fixture (64 training backgrounds, four rows per background). Stream the closes one at a time, scaled by the fixed multiplier 100. Only the final candle permits WAIT/LONG/SHORT. Follow the chosen action with two forced WAIT steps. For those steps expose only phase and the committed action. Pay 100 log(final equity / 10000) on settlement, from the selected branch only. This preserves the native total net payoff while isolating delayed credit; it does not reproduce the native per-step reward schedule. There is no sign hint, optimal-action label or counterfactual reward in replay. Full episodes start from zero recurrent state.

Per seed use 32,768 ten-step episodes, 327,680 transitions, no restarts, one update per eight episodes from episode 256. Uniform replay over the last 4,096 complete episodes, batch 64 with replacement, full sequence backpropagation from the last pre-decision WAIT, the decision and two settlement steps. LSTM width 64, Adam 0.001, Huber loss, gradient norm 10, gamma 1 (finite episode), target copy every 100 updates. Epsilon decreases linearly from 1 to 0.10 over 16,384 episodes, then stays at 0.10. Use the final checkpoint only. This finite fixture has 64 distinct training backgrounds; repeated presentations do not add independent opportunities.

Evaluate each frozen learner on three separate 24-background banks (generator seeds 2026111061/62/63, years 2078/79/80), signal and balanced shuffled-future controls on identical inputs, at base and stress. One decision per chart for both costs and futures. A correct background requires all four rows correct. For every bank, seed and cost require at least 75% of profitable backgrounds to choose the correct direction, at least 75% of WAIT backgrounds to abstain, positive mean signal net and nonpositive mean null net. Retain all failures. Report selected Q versus realized return. Passing supports this synthetic mechanism only. Any market comparison remains a separate decision.

Run from the repository root using Python, NumPy and CUDA-enabled PyTorch. The one-time fixture export uses the project's original synthetic simulator. The learner, saved inputs, replay implementation and evaluations then run entirely inside this directory.

    python -B -m research.dqn_comparison.prepare
    python -B -m research.dqn_comparison.double_dqn.check
    python -B -u -m research.dqn_comparison.double_dqn.train

The learner writes its progress and final artifacts in double_dqn/run. [Progress](progress.md).
