# Active v4.7 training audit — 2026-09-28

**Completion update:** Training has now finished. The [completed-run review](D:/Project/Final-ml/versions/version4.7/completed_training_review.md) contains all eight checkpoint results and a separate evaluation of the exact final model. This document preserves the earlier 500k audit and its contemporaneous progress snapshot.

The current run has not demonstrated a profitable policy after simulated costs. Its 500,000-step checkpoint improves on the 250,000-step checkpoint and on the tested always-enter/random baselines, but still loses 21.55% on validation. The evidence does not support either “the reward is simply calculated backwards” or “more training will certainly fix this.” Measured weaknesses include a very weak gross trading edge, nearly uniform action probabilities, many steps without an effective action choice, dropout noise in PPO likelihoods, and heavily saturated trend features.

Latest progress observed at **15:14 Asia/Colombo**: **671,744 / 2,000,000 steps (33.59%)**, iteration 41, 400 optimizer update epochs reported, approximately 136 steps/second. The training process remained active. The newest completed full validation available for this audit was **500,000 steps**; the diagnostic findings below refer to that frozen checkpoint, not unsaved weights at 671,744 steps.

The audit did not change production code, hyperparameters, datasets, model weights or normalizers, and did not stop or restart training. New files contain diagnostics and this report. The frozen-policy probe ran on CPU with one Torch thread; full baseline rollouts did not train a network. No held-out test performance was used.

**Observed performance**

| Validation metric | 250k | 500k |
|---|---:|---:|
| Return, configured costs | -29.64% | -21.55% |
| Maximum drawdown, configured costs | 30.32% | 21.83% |
| Profit factor, configured costs | 0.611 | 0.676 |
| Trades, configured costs | 578 | 495 |
| Win rate, configured costs | 30.10% | 31.31% |
| Return, zero-friction replay | -6.41% | +2.91% |
| Profit factor, zero-friction replay | 0.903 | 1.048 |

These are two evaluations of one training seed on the same validation period. Improvement is real in these saved results, but is not evidence of robust profitability. There is no justified universal return threshold for a particular PPO timestep count. Separate evaluation and multiple seeds matter because RL results vary with the environment and training randomness. [Stable-Baselines3 evaluation guidance](https://stable-baselines3.readthedocs.io/en/master/guide/rl_tips.html)

A negative training `loss` is not itself a financial loss or an error: the logged PPO objective combines policy, value and entropy terms. Financial performance must be read from equity and trade results. Likewise, the latest `ep_rew_mean = -1.09` summarizes sampled training episodes, whereas -21.55% covers the full validation path; these quantities have different horizons and definitions.

**1. Execution costs exceed the measured edge — confirmed, highest practical importance**

Reconstructing the 500k real-friction trades while holding their observed quantities and execution events fixed gives:

| Component | Dollars |
|---|---:|
| P&L before execution costs, same observed trades | +306.16 |
| Fees | -766.49 |
| Slippage | -1,340.04 |
| Inferred spread | -354.21 |
| Funding | 0.00 |
| Net P&L | -2,154.59 |

The reconstruction agrees within $0.002. The average gross edge is about **$0.62/trade**, against **$4.97/trade** in modeled costs. At 250k the same reconstruction was already negative before costs (-$158.23). The zero-friction replay is a different experiment: it produces 535 trades at 500k, versus 495 with costs, because fills, equity, triggers and subsequent actions can change. Subtracting those two headline returns is not an exact cost attribution.

Eight complete baseline rollouts, each covering 43,186 validation transitions, provide context:

| Policy under the same environment rules | Configured costs | Zero friction |
|---|---:|---:|
| Remain flat | 0.00% | 0.00% |
| Always request long when possible | -25.25% | -0.02% |
| Always request short when possible | -25.71% | -2.40% |
| Uniform random actions, seed 42 | -27.82% | -5.79% |
| Saved 500k model | -21.55% | +2.91% |

The trained policy beats these entering baselines in this period, but does not beat staying flat. Buy-and-hold returns +115.30% in the evaluator; it has a different exposure and exit policy, so it does not establish that changing the model to “always long” would solve the problem. Costs must eventually be calibrated to the intended venue/order size with execution evidence. Reducing assumed costs just to improve the backtest would not establish an edge.

Evidence: [environment audit](D:/Project/Final-ml/versions/version4.7/audit_environment_evidence.json), [500k evaluation](D:/Project/Final-ml/models/version4.7/eval_results/step_500000/real_friction_summary.json).

**2. The policy remains almost uniform — confirmed on bounded samples**

The paired 500k model and normalizer were loaded without optimizer updates. Three 512-step stochastic validation trajectories supplied 1,536 observations. Mean policy probabilities were **HOLD 33.43%, LONG 34.53%, SHORT 32.04%**. Mean entropy was 1.09784, versus the three-action maximum of 1.09861: **99.93% of maximum**. The average margin between the best two actions was only 1.61 percentage points.

Deterministic evaluation chooses the largest probability, so a small long preference can produce many long decisions without representing a confident directional prediction. Among the 33 eligible entry observations in this sampled stochastic rollout, deterministic argmax chose long 32 times and short once, despite mean probabilities of approximately 33.26% / 34.86% / 31.88%. These are policy action probabilities, not calibrated probabilities that a trade will profit.

Recent logs show very small KL changes and a zero clipping fraction. This is consistent with small policy updates, not proof that gradients are absent. Entropy coefficient 0.03 and learning rate 0.00003 are candidates for later controlled experiments; comparing raw loss magnitudes alone cannot establish that either parameter is the cause.

**3. Most transitions cannot change exposure — confirmed; learning impact remains a hypothesis**

There is one permitted open position and a 48-bar reentry cooldown. While a position is open or cooldown is active, all three requested actions have the same effective behavior. In the full saved deterministic evaluation, such states cover **95.93% at 250k and 82.08% at 500k**. At 500k the agent enters on approximately 6.40% of flat, cooldown-eligible steps.

The always-enter/random baseline rollouts have roughly 98% blocked steps, and the bounded stochastic model probe has only 33 eligible entry observations out of 1,536. These are measured validation diagnostics, not a direct measurement of the active training rollout's eligible fraction. They indicate that raw timestep count can greatly exceed the number of meaningful entry decisions. Rewards on blocked steps still teach the critic; their actor contribution can add noise without identifying a useful action difference.

The current task controls entry timing and direction, with fixed sizing and automatic exits. It does not let the actor close or resize an open trade. `MIN_HOLDING_STEPS=48` freezes trailing updates; protective SL/TP exits remain active, so a trade lasting less than 48 bars is not evidence of a broken minimum-duration rule.

There is also missing direct risk information: execution uses absolute ATR, SL/TP levels and running extrema, but the observation does not directly expose ATR/price or distance to active SL/TP. A synthetic pair with identical initial observations but different ATR produces different next rewards and open-position outcomes. This demonstrates incomplete instantaneous state information; it does not prove that the LSTM cannot infer some information from historical volatility features.

The ATR floor of 0.5% of price is active on **61.44% of training rows and 81.05% of validation rows**. With the configured multipliers, the floor implies approximately 0.75% SL and 1.5% TP price distances on those rows. This is a material strategy assumption, not an arithmetic defect. It also means much of the stop sizing is governed by the floor rather than raw ATR.

Sources: [action gating](D:/Project/Final-ml/trading_env.py:818), [ATR floor](D:/Project/Final-ml/trading_env.py:587), [account observations](D:/Project/Final-ml/trading_env.py:775).

**4. Custom-network dropout introduces a PPO likelihood mismatch — confirmed, measured effect modest**

The extractor contains five dropout layers with probability 0.2. The installed RecurrentPPO collects rollout log probabilities in evaluation mode, then recomputes them during optimization in training mode. Dropout therefore changes the distribution used for the likelihood comparison, even before any parameter update. PPO's surrogate uses old/new action likelihood ratios. [PPO paper](https://arxiv.org/abs/1707.06347)

The audit replayed saved 64-step LSTM sequences with their original initial states. With unchanged weights, train-mode likelihood ratios ranged from **0.98313 to 1.02179**, with standard deviation 0.00400 across 12,288 measurements. None crossed the configured 0.15 clipping band. In evaluation mode the maximum ratio error was only 0.000000238. Train-mode critic values also varied (mean absolute difference 0.01854).

This confirms avoidable optimization noise and justifies a controlled no-dropout comparison. It does **not** establish dropout as the dominant cause of the -21.55% return: its measured ratio disturbance is small for this nearly uniform checkpoint.

The network otherwise has the expected **60 market + 16 account inputs**, four correctly positioned time features, a 128-dimensional extractor output and one 128-unit actor LSTM layer. Total parameter count is 488,356. Attention is disabled. No wrong input slice, feature-order mismatch, exploding observation normalization or incompatible model/normalizer pair was found. No sampled normalized observation hit VecNormalize's clipping limit. Model parameters remained unchanged during the probe.

Evidence: [network audit](D:/Project/Final-ml/versions/version4.7/audit_network_evidence.json), [dropout implementation](D:/Project/Final-ml/custom_networks.py:15).

**5. Features have saturation and weak measured predictive content; feature count alone is inconclusive**

All 60 retained market features vary in both datasets. The sampled correlation check found no pair above 0.95 absolute Pearson correlation. Effective correlation rank is approximately 21.5 in training and 19.4 in validation; this is a redundancy diagnostic, not an estimate of the optimal feature count or the number of useful signals.

One specific preprocessing weakness is substantial saturation: **daily `ema_cross` equals a clipping boundary on 56.21% of training rows and 70.91% of validation rows**. Its validation mean shifts by about 0.98 training standard deviations, while its standard deviation falls to 0.279 times the training value. Four-hour `ema_cross` is clipped on 25.04% / 19.56%. Dividing a persistent level by its rolling standard deviation can saturate the representation; sign is preserved, but magnitude differences are lost. Later VecNormalize cannot recover that discarded information.

A fixed ridge regression probe, fit only on training features with no hyperparameter search, predicted future log returns over contiguous intervals:

| Horizon | Validation correlation | Validation R² | Direction accuracy | Always-long direction accuracy |
|---|---:|---:|---:|---:|
| 1 bar | 0.062 | -0.0016 | 52.48% | 47.74% |
| 16 bars | 0.086 | -0.0012 | 50.65% | 51.43% |
| 48 bars | 0.063 | -0.0194 | 53.28% | 53.39% |

The probe uses sparse samples, not every validation row, and is not a trading strategy. Prediction MSE did not improve on the train-mean baseline. This gives little evidence of a strong simple linear return signal, but cannot rule out useful nonlinear or path-dependent information. Neither “add more indicators” nor “60 features is too many” is established. Feature-group ablations and a direct representation of execution risk are better-supported next experiments.

Evidence: [data/feature audit](D:/Project/Final-ml/versions/version4.7/audit_features/evidence.json), [trend scaling](D:/Project/Final-ml/feature_engineering.py:237).

**6. Reward and data-integrity checks passed within their tested scope**

- Across all eight complete baseline rollouts, each reward matched `100 * log(equity_after / equity_before)` exactly; summed reward matched the endpoint log return within 1e-12. Saved trade P&L reconciled to the balance change within approximately $0.000001. No evidence of double-counted costs or a reversed reward sign appeared under the active configuration.
- Long/short synthetic gap tests preserved fills when later candle information changed. No ambiguous same-candle SL/TP hits occurred in the eight baseline rollouts. This does not resolve intrabar ordering in every possible dataset.
- The full regression suite passed **35 tests**, including transition causality, terminal snapshots, data gaps, merge bounds, feature contracts, checkpoint recovery and resume-related checks.
- Training has 215,477 rows across 32 contiguous sessions; validation has 43,187 rows in one session. Both are finite, sorted and unique, with zero invalid OHLC rows, negative-volume rows or invalid taker-volume rows. Training contains 73 off-grid timestamps and 27 zero-volume rows. Session splitting handles execution across gaps; historical rolling indicators still use row-count windows, so missing bars can change their elapsed duration.
- Dataset manifests and source feature hashes match. Actual merged values match their completed source candles, with no negative feature ages or configured tolerance violations. Bounded prefix checks on 15m/1h/4h/1d features found no earlier-value changes when later raw data was appended, and matched saved features exactly. These tests support causality but are not an exhaustive proof against every possible leakage path.
- One historical shared-boundary 5m close differs from the base timeframe by $98.56. The 5m columns are excluded from the model. Shared-boundary 1h/4h/1d closes matched. This isolated archival inconsistency does not explain the current validation loss.
- The 500k model/normalizer contracts and audited production implementation hashes agree. No accidental mixture of older environment code and the current saved checkpoint was found.

Two additional defects deserve maintenance work but do not explain the observed loss: the environment accepts a synthetic impossible OHLC candle (`high < low`) instead of rejecting it; and `risk/max_drawdown` logs the terminal current drawdown rather than the maximum over the episode. `risk/sharpe_approx` is a mean/std ratio of episode rewards, not an annualized trading Sharpe. Use the full evaluator's equity-based metrics for risk comparisons. [Metric logging](D:/Project/Final-ml/train_agent.py:169)

**Recommended follow-up, in order**

1. Preserve this run as a fixed comparison. Its existing 750k and 1m evaluations can show whether gross edge and net performance continue improving. Continued training is an experiment, not a profitability promise; changing code mid-run would compromise its recorded contract.
2. In an isolated new version, correct OHLC validation and metric naming, and run a matched no-dropout training comparison. Keep data, seed, costs, budget and all other settings fixed when measuring the dropout effect.
3. Expose causal ATR/price and position-risk distances. Compare this representation separately from changes to network size. Track the fraction of eligible decisions during training.
4. Compare trend representations with less saturation, then feature-group removals. Fit any learned transforms on training data and preserve split boundaries. Avoid tuning repeatedly against the held-out test set.
5. Evaluate decision-aware actor updates or supported action masking while retaining critic learning and recurrent history through blocked steps. A decision-event environment needs correct elapsed-time discounting; simply dropping blocked transitions or shortening cooldown is not an equivalent fix. Tune entropy/learning rate only through separate controlled comparisons.
6. Require positive net performance against flat and simple baselines with the intended costs, then check multiple seeds and separate time windows before drawing a robustness conclusion. Keep the final held-out test for a preselected candidate.

The audit scripts are [environment](D:/Project/Final-ml/tests/audit_current_env.py), [features](D:/Project/Final-ml/tests/audit_current_features.py), and [network](D:/Project/Final-ml/tests/audit_current_network.py). They write diagnostic outputs, not production artifacts. Rerunning them later may overwrite this evidence using newer evaluations or different current code; the recorded JSON source hashes identify the implementation audited here.
