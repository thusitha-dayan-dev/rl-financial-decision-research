# Completed v4.7 training review — 2026-09-28

**This run did not produce a profitable validation policy under the configured execution costs.** All eight scheduled validation checkpoints lost money. The exact saved final model was evaluated separately and also failed: **-23.40% return, 24.20% maximum drawdown, and 0.671 profit factor**. Its separate zero-friction replay also lost **5.60%**, with profit factor **0.907**, so the failure cannot be characterized solely as a profitable policy being held back by fees.

Training completed normally at **2,015,232 environment steps**. The small overshoot of the requested 2,000,000 target comes from finishing a 16,384-transition PPO rollout. The scheduled 2M evaluation precedes the final rollout's optimizer update, so its -27.37% return is not the exact final artifact's result. The final model and paired normalizer were loaded for a separate validation-only evaluation without further training. The held-out test split was not used.

| Snapshot | Net return | Maximum drawdown | Profit factor | Trades | Zero-friction replay return |
|---|---:|---:|---:|---:|---:|
| 250k | -29.64% | 30.32% | 0.611 | 578 | -6.41% |
| 500k | -21.55% | 21.83% | 0.676 | 495 | +2.91% |
| 750k | **-13.21%** | **14.21%** | **0.778** | 425 | **+9.72%** |
| 1M | -21.12% | 22.03% | 0.631 | 399 | +0.60% |
| 1.25M | -24.86% | 26.17% | 0.652 | 508 | -2.78% |
| 1.5M | -27.06% | 27.69% | 0.648 | 575 | +1.30% |
| 1.75M | -27.04% | 27.24% | 0.618 | 512 | -0.02% |
| 2M scheduled evaluation | -27.37% | 28.17% | 0.610 | 521 | +2.40% |
| Final saved model, 2,015,232 | **-23.40%** | **24.20%** | **0.671** | **523** | **-5.60%** |

The best observed checkpoint is 750k, but it remains a losing policy. Later training did not sustain its improvement. This does not establish that the algorithm can never learn the task, or that more steps could never help; it does mean this run gives no sound basis for expecting an automatic recovery merely by extending its budget.

**Final model economics**

The final policy turns a simulated $10,000 into **$7,659.97**, with 31.74% winning trades. Reconstructing its 523 observed trades before execution costs gives approximately **+$245.64**. Those same trades incur **$805.90 fees, $1,406.97 slippage and $372.80 inferred spread**, or **$2,585.66 total costs**, leaving **-$2,340.03**. Funding is zero in this run.

That is approximately **$0.47 gross edge versus $4.94 modeled cost per trade**. The reconstruction agrees within $0.002; trade P&L agrees with the final balance change within $0.000001. This holds quantities and execution events fixed and is not a simulation of what the policy would do without friction. The full zero-friction replay produced 526 different-path trades and -$559.74, rather than the fixed-trade reconstruction's +$245.64. Changed fills, stops, account observations and subsequent actions explain why those two diagnostics must not be treated as the same experiment.

The final net result is better than the previously measured always-long, always-short and seed-42 random entry baselines (-25.25%, -25.71%, -27.82%) on the same validation period, but worse than the 0% flat baseline. It also remains substantially worse than this run's own 750k snapshot. Beating a losing random baseline is insufficient for a profitable strategy.

**Saving and model selection behaved as configured**

The final ZIP and its exact normalizer exist. There is no qualified `best_model` artifact because selection requires positive net return, positive Sharpe, at least 10 trades and drawdown no greater than 20%. No scheduled checkpoint met these conditions. A final save only preserves the last trained weights; it is not an endorsement of their quality. The 750k evaluation/checkpoint artifacts remain available for comparisons.

**What this changes about the next implementation**

Preserve v4.7 as the completed baseline instead of continuing its current weights by default. The earlier [deep audit](D:/Project/Final-ml/versions/version4.7/training_audit.md) identified dropout-dependent PPO likelihood noise, many transitions with no effective action choice, missing direct ATR/price and position-risk distances, and saturated trend features. Its quantitative network probes were taken at 500k, not at the final snapshot; their sampled probability values should not be presented as final-model probabilities.

The next comparison should first remove extractor dropout while keeping the dataset, seed, budget, execution costs and other settings fixed. A separate comparison should add causal volatility and active-stop/target information. Then test trend scaling and feature groups. Mixing all these changes into a single run would make it hard to identify the cause of any improvement. Correct OHLC validation and misleading risk-log labels as maintenance work, without interpreting those defects as the cause of these losses.

Feature adequacy remains an empirical question. A full training run has not demonstrated that the current representation produces an edge large enough to cover costs. Earlier fixed linear probes were weak, but that does not rule out nonlinear information. Increasing indicator count or model size without controlled validation is not justified by these results. Costs also need evidence-based calibration to the intended execution conditions; lowering them to make a backtest positive is not validation.

This is one seed and one repeatedly observed validation period. Any promising next candidate should later be assessed across seeds and time windows, with a final held-out test reserved for a preselected candidate. No additional full training was started during this review, and no production code or saved model was modified.

Evidence: [combined evidence and verified input hashes](D:/Project/Final-ml/versions/version4.7/completed_run_review/evidence.json), [final evaluation summary](D:/Project/Final-ml/versions/version4.7/completed_run_review/real_friction_summary.json), [zero-friction summary](D:/Project/Final-ml/versions/version4.7/completed_run_review/zero_friction_summary.json), [final trade cost reconstruction](D:/Project/Final-ml/versions/version4.7/completed_run_review/final_costs.json), [scheduled checkpoint cost reconstructions](D:/Project/Final-ml/versions/version4.7/completed_run_review/checkpoint_costs.json), and [evaluation script](D:/Project/Final-ml/tests/review_v47_completed.py). The CPU evaluation completed all 43,186 validation transitions for each friction setting. All eight scheduled model/normalizer pairs matched the final run contract, and model parameters and saved artifacts remained unchanged.
