# RL failure audit — 2026-09-28

The current code contains reproducible simulator and reward-contract defects despite completing training without exceptions. The strongest confirmed defect is processing the same candle twice against a stop tightened using that candle's own high/low. This materially worsens even non-learning baseline policies. Profitability after correcting the simulator is **not established**.

Scope: current working-tree v4.5 code, version notes and logs, 82 saved v4.0–v4.5 evaluation summaries, processed data checks, synthetic reproductions, and 30 full-validation baseline runs. Production source, data, existing model files, and the user's pre-existing edits were not changed. Diagnostic scripts disable realtime trade-file logging.

## What the saved results actually show

At the recorded 2,000,000-step evaluation:

| Metric | Real execution costs | Zero execution costs |
|---|---:|---:|
| Return | -44.12% | -13.84% |
| Trades | 684 | 684 |
| Win rate | 20.03% | 34.36% |
| Profit factor | 0.306 | 0.701 |
| Mean holding duration, 15-minute bars | 15.15 | 15.15 |

Real-cost net loss is $4,411.75; explicit fees are $970.44. Removing fees alone cannot explain the loss. The zero-cost policy trajectory can change because fills, stops, account observations, and subsequent actions change, so the two returns are not an exact dollar cost decomposition.

These are genuinely negative account returns, not just the expected negative sign of `entropy_loss` or `policy_gradient_loss`. At the end of training, `explained_variance=0.836` describes value prediction, not profitable trade selection.

The best recorded v4.5 real-cost evaluation is still -22.98% at 750,000 steps. More steps did not produce a profitable result in this run. Validation covers 43,187 rows, 2023-12-13 to 2025-03-06. No model selection or strategy testing was performed on the held-out test split; it was inspected only for data structure and feature transforms.

## 1. Confirmed: the same candle is replayed against a newly tightened stop

Source: `trading_env.py:782`, `:918`, with trailing updates at `:646` and `:668`.

`step()` checks stops at the current index, increments the index, and checks stops again. The next call checks that second candle again. `_check_stops_and_gaps()` both executes stops and tightens them using the candle's high/low. Thus, on the repeated call, the candle's earlier open/low/high is compared with a stop that did not exist at that time.

Minimal zero-cost reproduction:

1. Open long at 100, ATR=1, initial SL=98.5, TP=103.
2. Next candle is O=100, H=102, L=99, C=101. The original stop and target were not hit.
3. First processing tightens the SL to 100.5 after reading the high.
4. Next `step(HOLD)` reprocesses this candle and closes at its old open=100 as `gap_sl`, because 100 <= 100.5.

This is a retrospective execution, not a real gap. With only repeated-candle processing disabled, the same position remains open on the following candle in the reproduction.

Full-validation controlled ablation, identical random action streams (seeds 42, 43, 44), no learned policy and no parameter tuning:

| Simulator variant | Mean random-policy return, real costs | Mean random-policy return, zero costs |
|---|---:|---:|
| Current production behavior | -43.49% | -15.69% |
| Process each candle only once | -32.54% | -0.06% |
| Also enforce the documented trailing freeze | -28.81% | -4.49% |

Zero-cost returns for the once-per-candle variant ranged from -6.94% to +5.79%; this is not evidence of profitable random trading. It demonstrates that much of the baseline's original negative result depended on simulator behavior. The extra freeze does not improve every metric, which is why separate ablations matter.

The saved **final** policy was also replayed with identical weights and its paired VecNormalize snapshot:

| Final-policy replay, real costs | Return | Trades |
|---|---:|---:|
| Current simulator | -42.53% | 682 |
| Only prevent repeated-candle processing | -33.16% | 679 |

This is a +9.38 percentage-point improvement from a simulator-only change, but the policy remains substantially unprofitable. Instrumentation counted 82 closures during repeated processing and 2,398 premature trailing modifications before the final step. Once mechanics change, account observations and later actions also change; this is a simulator ablation of the same policy, not a fixed-trade cost decomposition.

The final archive has 2,015,232 timesteps, whereas the historical table above is the callback evaluation at 2,000,000. Their returns therefore need not match. On the final-policy replay, 684 eligible entry states produced 600 LONG, 82 SHORT, and just 2 HOLD actions: the deterministic policy entered on 99.71% of available opportunities. The result does not demonstrate useful entry filtering, and is close to the current-simulator random-policy mean of -43.49%; three random seeds are insufficient to claim statistical equivalence.

## 2. Confirmed: the 48-bar trailing freeze is bypassed

Source: `trading_env.py:646–672` versus `:819`.

The age guard exists in the later dynamic-management block. The earlier stop-check function tightens SL regardless of position age. The reproduction tightens SL from 98.5 to 100.5 at age 1 despite `min_holding_steps=48`.

In the recorded 2M real-cost evaluation, median holding time is 9 bars; 95.03% of trades close before 48 bars. There are 588 `sl`, 42 `gap_sl`, and 54 `tp` exits. Early exits alone would not prove a bug: protective SL/TP must remain active during the freeze. The direct premature SL modification proves the contract violation.

Also, TP is recalculated from the current price after age 48 (`:825`, `:835`). The strategy therefore does not retain a fixed entry-based 1:2 payoff structure throughout a trade. Do not use a theoretical 33.3% break-even win rate for this moving-stop, moving-target, cost-bearing strategy.

## 3. Confirmed: returned reward and returned state refer to different times

Source: `trading_env.py:874`, `:901`, `:910–944`.

Reward and `prev_equity` are calculated before advancing. The returned observation/info are generated after advancing, stop execution, and possible final settlement. Consequently reward does not represent the equity transition returned with that action.

Reproduction: a one-step zero-cost episode ends at $10,024 from $10,000, but returns reward 0. The expected log-equity reward is approximately +0.2397. The final movement/settlement is absent from the reward stream when the episode ends.

On long episodes without a final open position, rewards can still telescope to approximately the correct total; that does **not** repair per-transition credit assignment or terminal omissions. This defect is distinct from the backward stop execution and is not isolated by the baseline ablation above.

Desired contract: choose and document a causal execution timeline, process each new candle once, settle terminal positions when required, and then calculate `100 * log(E_after / E_before)` from the same transition returned to the learner. Test individual transitions as well as episode reward totals.

## 4. Confirmed: the v4.4 volume-feature fix is partly undone in the environment

Source: `feature_engineering.py` log/z-score processing; `trading_env.py:131–132`.

The feature pipeline creates signed standardized `volume_ratio` values. The environment still treats these as raw nonnegative ratios and clips them to [0, 5]. On training data, negative values constitute 53.28% of base-TF volume ratios, 54.04% at 1h, 52.80% at 4h, and 50.88% at 1d. All become exactly zero before the network sees them.

This destroys distinctions between different below-average-volume states. Later VecNormalize cannot recover those distinctions. The 60-market + 16-account observation contract and final four time features are otherwise present, so this is a remaining preprocessing mismatch rather than the already-fixed v4.5 time-feature count issue.

## Learning and experiment design concerns, with narrower conclusions

- **Few effective entry decisions.** With one position and a 48-bar reentry cooldown, open actions are no-ops during most bars. Random baselines have no entry opportunity on about 97.7% of steps. Training still optimizes action log probabilities on those states. Whole-rollout entropy near the three-action maximum does not establish useful exploration at actual entry decisions. Measure eligible-state probabilities and compare a decision-time or properly masked formulation as an experiment.
- **Costs remain significant after the simulator ablation.** Once-per-candle random policies still average -32.54% with costs. Fixing execution correctness does not create predictive edge. Measure a simple supervised entry-payoff baseline and policy baselines before adding another architecture.
- **The ATR floor changes the effective strategy.** `max(ATR, close*0.005)` is active on 61.43% of training and 81.05% of validation rows. Thus “1.5x ATR / 3x ATR” usually means 0.75% / 1.5% price distances on validation, before trailing and costs. This is a design choice, not inherently a bug, but experiments must describe the actual rule.
- **Dropout changes PPO log probabilities without a weight update.** GRN dropout is 0.2. Installed RecurrentPPO collects rollouts in evaluation mode and optimizes in training mode. In a repeated-initial-observation probe, unchanged-weight probability ratios ranged from 0.958 to 1.048, with no samples beyond the 0.15 PPO clip threshold; evaluation-mode log probabilities matched exactly. This is a secondary optimizer-noise concern, not evidence that dropout caused the large losses. Details are in `audit/saved_policy_diagnostics.json`.
- **GAE is an experiment, not the first fix.** With gamma=.999 and lambda=.95, a TD residual 48 bars away has trace weight about .0813. Dense rewards and value bootstrapping mean this is not a hard 20-bar learning horizon. Correct the transition contract before interpreting or tuning credit assignment.

## Evaluation/reporting defects separate from training losses

- `evaluate.py:34` still uses three positions, legacy best-model paths, constructor defaults for several trading rules, and `action[0][0]` at line 132 even though PPO now returns discrete actions. The training callback uses `ProfessionalTradingEvaluator`, so these standalone-script problems do not explain its saved v4.5 validation losses.
- `trading_env.py:455` logs slippage as a price displacement per coin. `trading_evaluator.py:288` sums those values as `slippage_cost` without multiplying by traded quantity and without including entry slippage. The recorded 45,214.74 value is **not a dollar account cost**. Account PnL uses adjusted fill prices separately.
- Funding is charged to balance and then separately subtracted from reward. Default funding is zero, so this latent double-counting does not cause this run's losses.

## Why the version changes have not resolved it

Earlier notes describe changing shaped rewards, directional penalties, and exploration incentives. v4.0 moved toward a cleaner equity objective, while v4.1–v4.5 repaired several feature/runtime contracts. However, successful execution and correct tensor shapes do not establish correct market transitions. The trailing freeze described as fixed in v4.0 still has a bypass, and the signed volume transformation added in v4.4 still has a conflicting downstream clip.

The notes also mix verified defects with hypotheses about feature redundancy, training duration, calendar memorization, and directional balance. A long-only policy in a rising market is not automatically reward hacking; equal long/short exposure is not a profitability objective. Likewise, a causal rolling window using past training-period observations at the start of validation is not automatically future leakage. Evaluate these choices with fixed baselines and controlled changes instead of treating every hypothesis as a confirmed bug.

Historical results are useful context but not controlled head-to-head experiments: features, datasets, rules, and hyperparameters changed. The new ablation holds the validation data and action streams fixed.

## Recommended implementation order

1. Repair the execution timeline and enforce one stop evaluation per candle. Add a regression test for the exact retrospective-gap case above.
2. Enforce the trailing age rule in one place; keep protective stops active. Decide whether TP is fixed or moving and test the chosen rule.
3. Align reward, returned equity, histories, and terminal settlement. Verify rewards telescope over synthetic profitable and losing episodes.
4. Preserve signed standardized volume values; unify training/evaluation environment construction and discrete-action handling; correct cost reporting units.
5. Rerun flat, long, short, and seeded random baselines under zero and real costs. Then train a fresh, simpler baseline with multiple seeds, fixed splits, and saved configuration/data provenance. Evaluate whether it beats flat and execution-matched baselines before increasing complexity.

Do not resume an old model and interpret an improved simulator replay as newly learned skill. Changes to transitions/rewards/features require fresh controlled training to establish performance. No full training run was launched for this audit.

## Reproduction artifacts

- `scratch/audit_rl_failure.py`: synthetic defects, feature checks, historical summary extraction, 30 baseline runs.
- `scratch/audit_saved_policy.py`: saved final-policy replay, repeated-stop instrumentation, and dropout probe.
- `versions/version4.5/audit/diagnostics.json`
- `versions/version4.5/audit/baseline_ablations.csv`
- `versions/version4.5/audit/historical_evaluations.csv`
- `versions/version4.5/audit/saved_policy_diagnostics.json`

Run from repository root with `python scratch/audit_rl_failure.py` and `python scratch/audit_saved_policy.py`. These scripts and JSON/CSV outputs are local artifacts covered by existing ignore rules; this Markdown report is under the version folder.
