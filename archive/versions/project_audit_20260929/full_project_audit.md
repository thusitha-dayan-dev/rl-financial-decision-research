# Full project and version-history audit — 2026-09-29

**Final forensic extension:** The [22-section investigation](D:/Project/Final-ml/versions/project_audit_20260929/forensic_investigation.md) adds a complete 43,186-step replay, 953 independent accounting assertions, a catalog of every input, regime/baseline analyses and full training-log extraction. The dropout comparison has finished: exact-final return **-27.7082%**, versus baseline **-23.4003%**. Its final result supersedes the interim progress snapshot retained below.

**Follow-up:** A complete frozen-policy validation replay removing the false-gap surcharge improves return by only $14.73, from -23.4003% to -23.2530%; it does not restore profitability. See the [profit-restoration experiment](D:/Project/Final-ml/versions/project_audit_20260929/profit_restoration_review.md) for the measured intervention and an optimistic bound on the known ambiguous exits.

The current model has not demonstrated a profitable trading policy. The completed v4.7 model returned **-23.4003%**, with **24.1967% maximum drawdown**, **0.6714 profit factor**, and **523 trades** on the configured-cost validation path. Its balance fell from $10,000 to $7,659.97. The best scheduled checkpoint was 750k, still **-13.2064%**. The final zero-friction replay was also negative, **-5.5974%**.

The evidence supports a combination of **insufficient entry selectivity relative to execution costs, inefficient action learning, and training/evaluation state mismatches**. There are additional execution and reporting defects, but the measured small defects cannot account for the whole loss. No single correction has yet been shown by a completed controlled comparison to restore profitability.

This audit adds reproducible diagnostics and reports. Production source, datasets, saved models, normalization statistics, and the running dropout experiment were preserved. All **35 existing regression tests passed**. Passing those tests establishes their specific contracts; it does not invalidate the new findings below.

**Scope and evidence**

The review covers the active PPO path in all root Python modules and both experiment scripts: configuration, ZIP ingestion, indicators, timeframe alignment/splits, environment/accounting, custom network, training, normalization, saved-artifact contracts, evaluation and comparison orchestration. It includes **31 historical version folders, 31 Markdown documents and 32 log files**, plus the separately frozen v4.8 comparison. Old logs are not necessarily independent runs and do not consistently retain exact source/data/model pairs.

Data checks cover train/validation and raw history through the validation cutoff: **458 ZIP files and 1,136,758 source rows** across five timeframes. Training has 215,477 rows in 32 contiguous sessions; validation has 43,187 rows and 43,186 transitions. No held-out test performance was inspected or used for selection in this audit. This is a scoped review of retained artifacts, not an exhaustive proof covering every possible input or an independent rerun of every historical version.

Source hashes and inventory: [coverage manifest](D:/Project/Final-ml/versions/project_audit_20260929/coverage_manifest.json), [version inventory](D:/Project/Final-ml/versions/project_audit_20260929/history_inventory.json). Audited Git revision: `320a2fa49b5e8526b56c15ccb5640dcd48824d79`.

**1. High priority: account observations leave the training distribution during full evaluation**

Training resets balance, equity peak and trade count after random episodes of at most 2,000 transitions. Validation runs continuously for 43,186 transitions. The same running normalization fitted to the short training episodes is applied to both market and account features, with clipping at ±5.

Using each saved equity/trade path and its exact paired normalizer, excluding the last terminal observation which the evaluation actor never sees:

| Saved policy | Drawdown/equity-to-peak clipped | Trade-count feature clipped |
|---|---:|---:|
| 250k | 85.84% | 92.86% |
| 500k | 66.73% | 92.85% |
| 750k | 31.70% | 90.96% |
| 1M | 60.96% | 90.22% |
| 1.25M | 77.54% | 92.37% |
| 1.5M | 86.63% | 92.69% |
| 1.75M | 81.55% | 91.47% |
| 2M callback | 90.80% | 91.43% |
| Exact final | **69.87%** | **91.79%** |

For the final normalizer, training drawdown mean/std are approximately 1.067%/1.018%; drawdowns above roughly **6.16%** collapse to the same normalized input. Drawdown and equity-to-peak are redundant encodings of the same quantity, not two independent failures.

The trade-count mismatch is structural even for a profitable policy. One position, earliest exit on the following candle, and a 48-bar cooldown permit entries at earliest offsets 0, 49, 98, ...: at most **41 entries in a 2,000-step training episode**. The final validation trade-count feature starts clipping at the 44th entry, observation 3,546. Its raw `count / 50` encoding is saturated for 90.55% of validation observations. These later counts cannot occur in a normal training episode.

Drawdown clipping begins at observation 13,010, after losses already exist. It therefore cannot explain the initial losses by itself; it may impair later decisions or recovery. Trade-count shift occurs earlier. The measurements establish an observation mismatch, not its exact causal share of the financial loss.

A correction should give bounded account variables a stable, deliberate scale and align account-state horizons between training and evaluation. Simply increasing the clipping limit would expose the actor to larger unfamiliar values. Changed observation semantics require fresh model/normalizer artifacts and a controlled retrain.

Code: [reset state](D:/Project/Final-ml/trading_env.py:253), [account encoding](D:/Project/Final-ml/trading_env.py:775), [normalizer](D:/Project/Final-ml/train_agent.py:309). Evidence: [learning diagnostics](D:/Project/Final-ml/versions/project_audit_20260929/learning_evidence.json).

**2. High priority: episode settlement and PPO continuation targets describe different tasks**

At the random episode limit or data-session endpoint, the environment forcibly closes an open trade, sets cooldown, and returns `truncated=True`. Installed SB3 then adds `gamma * V(terminal_observation)` to the rollout reward. The terminal observation describes an artificially liquidated flat account; actual execution then resets to a different date and account.

A synthetic pair with identical pre-action observations and identical market movement ends with position count 0/cooldown 1 for a capped episode, versus position count 1 for the continuing episode. Their immediate equities are nearly identical because mark-to-liquidation equity already includes exit costs. Thus this is **not evidence of a large duplicate terminal fee**. It is a hybrid settlement/continuation objective: a sampling boundary changes the financial state while the learner still estimates continuation from that modified state.

An 8,192-step frozen training-data probe produced eight truncations, three with forced liquidation. Added continuation values were -0.540 to -0.974 normalized reward units. These are value estimates, not eight additional cash losses, and their negative sign alone does not prove an error. The inconsistency is in which state/task is continued.

Choose explicitly between a finite economic episode with settlement and terminal value zero, or a continuing trading task whose sampling cutoff preserves the continuation state. A known finite horizon also needs remaining time in the state. Dataset gaps need an explicit separate policy; blindly changing every truncation into termination is not a sound general fix. [Gymnasium time-limit semantics](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/) distinguish economic termination from an external sampling cutoff.

The training start sampler can also start near a session end: analytically about 15.48% of sampled episodes hit that endpoint before their selected cap, and 6.73% are shorter than 500 steps. Expected actual length is approximately 1,138, despite a configured 500–2,000 cap. These are expectations under the implemented sampler, not measured historical rollout frequencies.

Code: [episode boundary](D:/Project/Final-ml/trading_env.py:842). Evidence: [execution diagnostics](D:/Project/Final-ml/versions/project_audit_20260929/execution_evidence.json), [frozen targets](D:/Project/Final-ml/versions/project_audit_20260929/learning_evidence.json).

**3. High priority: most sampled actions cannot affect a trade decision**

The actor controls entry timing and direction. Size and exits are automatic; it cannot close or resize an existing position. While a position exists or cooldown is active, all three actions have the same effect. `MIN_HOLDING_STEPS=48` freezes trailing updates; it does not block protective SL/TP exits.

In the new frozen final-policy probe on training data, only **170 / 8,192 transitions (2.075%)** were eligible entry decisions. Mean eligible probabilities were HOLD 35.67%, LONG 37.08%, SHORT 27.25%. Overall entropy was 94.61% of the three-action maximum. These action probabilities are not probabilities that a trade will be profitable.

On eight diagnostic 512-step sequences, the summed policy-gradient norm from blocked actions was **3.68–20.55 times** the eligible-action contribution, using the same denominator. At action-equivalent states the expected local action gradient is zero; a finite sample can nevertheless produce a large noisy gradient. This is evidence of inefficient actor learning, not a theorem that these terms always cause harmful updates. Critic learning and recurrent state updates still need the market transitions.

The actor is connected and has nonzero gradients. Entropy-gradient norms were 0.011–0.041 versus policy-gradient norms 0.194–0.574; the new evidence does **not** support the claim that entropy dominates merely because its scalar loss is larger. Seven of eight total norms were below the 0.5 clipping threshold, so global clipping does not appear to have disabled the actor in this probe.

These are frozen CPU diagnostics with evaluation-mode dropout, fixed normalization and no optimizer steps, not a replay of the historical training minibatches (2,048 samples across eight environments). Parameters were unchanged, and recurrent sequence log-probability replay error was below 6e-7. A future experiment can suppress actor losses on equivalent-action states while preserving critic/recurrent training. This requires a carefully tested recurrent implementation; plain RecurrentPPO does not automatically do it.

With gamma=0.999 and lambda=0.95, GAE's **TD-residual** half-life is 13.25 bars. That is not a 13-bar reward horizon: gamma's reward half-life is 692.8 bars, and the critic plus dense mark-to-market rewards can propagate longer effects. Raw 2M timestep count therefore does not establish either sufficient decision samples or convergence.

Code: [action gate](D:/Project/Final-ml/trading_env.py:816), [opening constraints](D:/Project/Final-ml/trading_env.py:536). Evidence: [learning probe](D:/Project/Final-ml/tests/full_audit_learning.py).

**4. Measured economic cause: the observed edge is much smaller than costs**

The completed final model's observed executions reconcile as follows, holding quantities and execution events fixed:

| Component | Dollars |
|---|---:|
| Gross P&L before fees/spread/slippage | +245.64 |
| Fees | -805.90 |
| Slippage | -1,406.97 |
| Spread | -372.80 |
| Funding | 0.00 |
| Net | **-2,340.03** |

This is about **$0.47 gross edge versus $4.94 costs per trade**. Reconstructed net agrees within $0.002, and trade P&L sums agree with balance within $0.000001. It explains the accounting loss without a reversed reward sign. A zero-friction policy replay changes fills, triggers, account state and later actions, so its headline return cannot simply be subtracted to obtain exact costs.

To check whether current features easily identify profitable entries under the actual exit rules, a fixed probe evaluated both long and short single-entry outcomes every 48 bars, with a 96-bar maximum hold: 4,397 training candidates and 897 validation candidates. Average validation long/short outcomes were **-0.05688% / -0.05439% of initial equity per trade**. Both directions lost at 38.13% of candidates. Hindsight could pick a profitable direction at 61.87%, but this is an infeasible oracle, not an implementable strategy.

A fixed ridge model trained only on the training split with all 60 current features had validation prediction correlations 0.0157/0.0401 and negative R² for long/short net payoff. Trades it predicted positive still averaged **-0.04608%** of initial equity. Adding ATR/price alone barely changed the result. There was no validation hyperparameter search.

This is a useful failed diagnostic of easily accessible entry edge. It does not prove that nonlinear models or LSTM history cannot work. Candidate trades can overlap, and a 96-bar cap differs from unlimited holding, so these are not compounded portfolio backtests. The reward identity error in these probes was below 1.7e-13.

Fees, slippage and funding assumptions need eventual calibration to the intended execution venue/order size. The code's leverage, shorting and zero default funding are simulation choices. Changing costs merely to make a backtest positive would not demonstrate a trading edge.

Evidence: [fixed-trade attribution](D:/Project/Final-ml/versions/version4.7/completed_run_review/final_costs.json), [entry-payoff probe](D:/Project/Final-ml/versions/project_audit_20260929/entry_payoff_evidence.json).

**5. Data and features: no demonstrated active ingestion leak; real representation limitations**

Raw ZIP values and master data matched across all six retained OHLCV/taker-volume columns. No source/master timestamp differences, conflicting duplicates, parsing failures, invalid retained OHLC prices or nonfinite retained values were found in the checked scope. Timestamp-resolution changes were handled per source file. Bounded completed-candle joins prevent stale higher-timeframe values being revived across gaps.

A separate check of unusual raw close timestamps found **zero training and zero validation rows** selecting a candle before its actual recorded close plus timestamp quantum. Four nominally early source candles precede the training start; the other anomalies are nominally late. Late anomalies affect 172 distinct training rows (0.0798%), none in validation. Some source close-time metadata is malformed; it should be preserved/validated in future ingestion, but it is not an identified active future-data leak.

There are historical gaps and off-grid timestamps. Environment sessions prevent trading across gaps, but feature rolling windows still count rows across them. For example, 8.58% of training 15-minute 672-row normalization windows span a nonstandard elapsed duration, up to 1.201 times the nominal week. Corresponding rates are 7.94% for hourly 168-row windows and 4.99% for four-hour 84-row windows. Validation windows have standard spacing. This is a feature-semantics shift requiring gap-aware handling or explicit masks/warmup policy, not proof that every affected indicator is wrong.

Daily EMA-cross input is saturated on **56.21% of training and 70.91% of validation rows**. In saturated validation rows raw trend values approximately 3.60%–32.58% collapse to the same bound. Daily raw EMA trend is positive for 100% of validation observations versus 54.97% in training. Validation contains only 450 distinct completed daily candles; 43k repeated multi-timeframe rows are not 43k independent daily regimes.

All 60 retained market features vary. Earlier sampled diagnostics found no pair with absolute correlation above 0.95 and effective correlation rank around 21.5/19.4 train/validation. Feature count alone does not establish that there are too many or too few. Standardized momentum/MACD can change sign relative to the raw indicator because they encode deviations from a recent average; that is not automatically a mathematical sign error.

The actor lacks direct ATR/price and distances to active SL/TP/running extrema. Earlier synthetic tests produced different outcomes from identical instantaneous observations by varying hidden ATR. This establishes incomplete instantaneous risk state, although an LSTM may infer part of it from history. The ATR floor dominates **61.44% of training / 81.05% of validation rows**, so simply adding ATR is not guaranteed to solve entry selection; the new payoff probe did not show such a benefit.

The dormant whole-dataset time normalization and hourly raw-volume branches are not triggered by current columns; full-versus-prefix environment preprocessing matched exactly for the checked 4,096-row prefixes. Requiring unused 5-minute features in the merge is unnecessary coupling, but **zero actual train/validation rows** were lost solely because of it. These are not current loss explanations.

Evidence: [data audit](D:/Project/Final-ml/versions/project_audit_20260929/data_evidence.json), [close-time supplement](D:/Project/Final-ml/versions/project_audit_20260929/data_close_time_supplement.json), [gap-window measurements](D:/Project/Final-ml/versions/project_audit_20260929/data_rolling_windows.csv).

**6. Custom network: one confirmed optimization mismatch, no demonstrated disconnected actor**

The active architecture has 60 market and 16 account inputs, correctly ordered four time features, a 128-dimensional feature extractor, separate one-layer 128-unit actor/critic LSTMs, 488,356 parameters and no active attention. Current recurrent reset and likelihood replay checks pass. Historical frame-stack/attention concerns are not active in this PPO configuration.

Five extractor dropout layers use probability 0.2. Installed RecurrentPPO collects rollout log probabilities in evaluation mode and recomputes them in training mode. Dropout therefore perturbs likelihood ratios even without a parameter update. Earlier unchanged-weight measurements confirmed a modest mismatch; this merits the already-running dropout-off comparison, not a claim that dropout explains all losses.

At **00:31 Asia/Colombo on September 29**, that isolated same-seed comparison had logged **1,540,096 steps**, with completed evaluations through 1.5M. Dropout-off was worse than baseline at four of six completed checkpoints. At 1.5M it improved to **-23.32%** versus baseline **-27.06%**, while its zero-friction replay returned **-0.69%**. All six configured-cost checkpoints remain negative. This mixed interim result does not establish dropout as the main loss cause. It is not the final comparison and one seed cannot establish robustness. Initial weights, data, recipes and evaluation schedule were checked; random trajectories naturally diverge after removing dropout.

Evidence: [earlier network audit](D:/Project/Final-ml/versions/version4.7/audit_network_evidence.json), [controlled protocol](D:/Project/Final-ml/versions/version4.8_dropout_comparison/protocol.md), [comparison verification](D:/Project/Final-ml/versions/version4.8_dropout_comparison/verification.md).

**7. Confirmed smaller execution and reporting defects**

- A trailing stop clamped exactly to the prior close can be triggered at the next equal open and classified as `gap_sl`. That reason unconditionally adds a 1.5x slippage multiplier even without an economic opening gap. All **17 final gap-stop trades** occur at age 49 with effectively zero opening gaps. Removing only this surcharge from the same observed trades improves net by about **$17.78**, far below the $2,340 loss. Code: [surcharge](D:/Project/Final-ml/trading_env.py:459), [open test](D:/Project/Final-ml/trading_env.py:662), [trailing clamp](D:/Project/Final-ml/trading_env.py:720).
- Evaluator exposure counts the position after a candle, so a trade opened and stopped during that interval is counted flat. A synthetic one-bar trade reports 100% flat. Final reported exposure is **28.92%**, versus **30.13%** counting exposure at interval start. This affects reporting, not cash accounting. Code: [exposure collection](D:/Project/Final-ml/trading_evaluator.py:200).
- Two final exit candles touch both active stop and target. OHLC data cannot establish their order; the proximity-to-open heuristic is an execution assumption. They were not present in the earlier sampled-path count. Lower-timeframe replay or a sensitivity bound is needed, not a claim of known true order.
- The evaluator and standalone report use different Calmar annualization: final **-0.8873 versus -0.8038**. Sortino uses standard deviation of negative returns rather than all-period target downside RMS; the alternative produces -5.198 versus reported -2.789. Specify one definition consistently. These changes do not change net P&L. Code: [callback metrics](D:/Project/Final-ml/trading_evaluator.py:250), [standalone metrics](D:/Project/Final-ml/evaluate.py:227).

Evidence: [execution and metric reproductions](D:/Project/Final-ml/versions/project_audit_20260929/execution_evidence.json).

**8. Version history contains misleading diagnoses and weak acceptance criteria**

Several historical explanations overstate what their evidence proves:

- [v1.8](D:/Project/Final-ml/versions/version1.8/implement.md:4) treats 87.5% critic explained variance as proof of learned market direction. It measures value-target fit, not directional prediction accuracy or profitable entries.
- [v1.4](D:/Project/Final-ml/versions/version1.4/implement_v1.4.md:140) equates a 1,024-sample minibatch with a single 1,024-step BPTT sequence; [v1.6](D:/Project/Final-ml/versions/version1.6/implement.md:10) infers sequence length by dividing batch size by environment count. Recurrent buffer environment/episode/minibatch boundaries determine the actual sequences; neither shortcut establishes that claimed horizon.
- [v1.10](D:/Project/Final-ml/versions/version1.10/implementation_plan.md:20) claims a convex loss landscape after feature changes. No convexity result or experiment supports that claim for this deep PPO model.
- [v4.0](D:/Project/Final-ml/versions/version4.0/changelog.md:60) expects average duration at least 48 despite protective exits, and accepts return above -30%. Those criteria do not establish correct exit semantics or a useful trading strategy. The 2M setting was an experiment budget, not an algorithm-specific sufficiency guarantee.

Many versions changed rewards, features, costs, network and action rules together. Improvements or deterioration between those runs cannot isolate a cause, especially where source snapshots and data boundaries are unavailable. Repeatedly reusing the same validation period for redesign also makes it a development set; a later independent test is still needed. Multiple seeds and consistent evaluation are recommended by [SB3's evaluation guidance](https://stable-baselines3.readthedocs.io/en/master/guide/rl_tips.html).

Two earlier audit statements need explicit scope correction. The 500k network probe found no clipping in its short reset windows; the complete saved paths now show substantial account clipping. Likewise, absence of ambiguous fills on an earlier path did not cover the exact final model's two dual-hit candles. The new findings supersede broad readings of those statements while preserving the historical reports.

**Next implementation order**

1. Finish and retain the existing isolated dropout comparison. Do not mix unrelated changes into that run.
2. Establish one explicit episode/continuation contract, with tests for settlement, terminal observations and the actual SB3 target. Introduce stable account-state encoding and verify full-path clipping/train-support coverage. Evaluate these changes separately where feasible, using fresh artifacts.
3. Correct the false-gap surcharge and unify metrics; their small measured size should remain visible in comparisons.
4. Test actor learning only at effective decision states while retaining critic/recurrent transitions. Instrument eligible-state counts, gradient contributions and policy behavior before committing another large training budget.
5. Test nonsaturating trend/risk representations and gap-aware preprocessing against the same net-entry-payoff baseline. Add or remove features based on out-of-sample evidence, then compare a simpler network against the custom extractor.
6. Predeclare multiple seeds, chronological development folds and acceptance metrics. Require net returns after calibrated costs, drawdown and stable trade behavior relative to flat/simple strategies; reserve held-out performance for the finalized selection.

Fixing contracts makes the learning problem more coherent. It does not manufacture predictive information or guarantee profits. The current evidence is sufficient to prioritize those changes instead of assuming that an additional arbitrary number of PPO steps will resolve the problem.

**Reproduction**

Run from the project root; diagnostic scripts write their own evidence folder. They are bounded CPU probes and do not train or overwrite the production model. Reruns can overwrite audit outputs, so retain this report and hashes when comparing different source versions.

```powershell
python tests/full_audit_data.py
python tests/full_audit_data.py --close-times-only
python tests/full_audit_execution.py
python tests/full_audit_learning.py
python tests/full_audit_entry_payoff.py
python tests/full_audit_manifest.py
python -m unittest discover -s tests -p 'test_*.py' -v
python experiments/dropout_comparison.py status
```

The full-path normalization figures reconstruct stored observations from retained trajectories; the learning probe performs 8,192 additional frozen transitions on training data. Source code and installed SB3/Torch versions are recorded in the evidence. [Regression output](D:/Project/Final-ml/versions/project_audit_20260929/regression_tests.log). Independent detail: [data review](D:/Project/Final-ml/versions/project_audit_20260929/data_audit.md), [close-time review](D:/Project/Final-ml/versions/project_audit_20260929/data_close_time_supplement.md), [learning interpretation](D:/Project/Final-ml/versions/project_audit_20260929/learning_review.md).
