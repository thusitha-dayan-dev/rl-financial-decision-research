# v4.24 fixed-horizon signal: completed findings

Completed 2026-10-02 Asia/Colombo. Accepted run: `20261001T184248Z`. The original process completed normally; after the user requested continuation its existing outputs were verified. No duplicate run was started.

## Decision

No model/horizon combination passed the preregistered signal screen or had positive fee-hurdle means in every fold. All 18 real model/horizon/fold cases had negative MSE skill relative to the training-mean forecast. The predictions therefore increased squared error versus that simple constant baseline in every case. Some directional correlations are positive, so this is not proof that features contain zero information.

Only 3 of 18 real cases had a positive mean after taker fees alone, all in fold 2: Tree 4h (+0.746 bps), Ridge 12h (+0.066 bps), Tree 12h (+1.746 bps). Funding, spread, slippage and actual execution are omitted. These small gross-of-other-cost margins are not demonstrated net profits.

## Fee hurdle by fold

Values below are mean signed close-to-close returns minus taker fees, in basis points of initial notional per scoring window. They are NOT portfolio return percentages, account PnL, or executable-strategy returns. 1 bps = 0.01%.

| Horizon | Model | Fold 1 bps | Fold 2 bps | Fold 3 bps |
|---|---|---:|---:|---:|
| 1 hours | ridge | -8.323 | -9.489 | -9.805 |
| 1 hours | combined301_tree | -9.513 | -8.306 | -10.306 |
| 4 hours | ridge | -8.416 | -1.555 | -6.681 |
| 4 hours | combined301_tree | -14.366 | 0.746 | -9.315 |
| 12 hours | ridge | -22.953 | 0.066 | -3.590 |
| 12 hours | combined301_tree | -26.335 | 1.746 | -17.911 |

Gross-only nuance: 4h Ridge had positive Pearson IC in all folds (0.0159, 0.0758, 0.0130), but worse-than-training-mean MSE throughout and a negative fee hurdle in every fold. Correlation alone is insufficient. 12h fold-2 apparent directional gains also need comparison with persistent long exposure: always-long mean was 11.950 bps, above Ridge gross 10.072 and Tree gross 11.752 bps.

## Relation to prior experiments

v4.21 showed ordinary displayed crossing costs during one observed day were much smaller than native base assumptions, but delayed quote tails and excluded gaps prevent historical stress calibration. v4.22 showed frozen signals still did not consistently succeed when crossing costs were reduced with user fees retained. v4.23 showed optimistic cost relabeling/refitting did not remedy that. This v4.24 removes native SL/TP/trailing from the target entirely and still finds weak, inconsistent predictive performance under the tested recipes.

Thus a reward arithmetic defect or native exit logic alone is not established as the explanation for the negative RL results. The broader evidence supports a learnability/strategy-design problem under these tested features, targets, sampling and estimators. It does NOT isolate whether features, data coverage, model class, training sample density, regimes or trade selection is the decisive cause. These supervised diagnostics are evidence about learnability, not direct causal proofs about PPO.

## Scope and limits

Fixed horizons: 4/16/48 fifteen-minute bars, 1/4/12 hours. Current60 Ridge and combined301 Tree retain previous hyperparameters; paired target shuffle uses one fixed seed per fold. Training anchor stride remains 47 and fitting uses both endpoints strictly before scoring start. Each fold scores nonoverlapping windows, from its start, entirely inside the same previously studied TRAIN segment. Counts per fold: 4982/4982/4987 at 1h; 1245/1245/1246 at 4h; 415/415/415 at 12h.

No native positions, stops, trailing exits, leverage or portfolio compounding were simulated. Close-to-close prices are mathematical targets; simultaneous knowledge and execution at the close is not assumed feasible. Fees use 5 bps on each leg with actual endpoint/entry price ratio. Funding and crossing are absent from the illustrative hurdle. Nonoverlap does not ensure independence. No best horizon was selected, no tuning used these results, and no claim of statistical significance is made from a single shuffle or repeatedly inspected TRAIN folds.

## Verification

- Full pre-run suite: 148 tests passed, including target timing, endpoint/purge, direction controls and fee-hurdle arithmetic.
- Run completed 36 model fits; saved models reloaded and exact predictions, labels, metrics and screens reproduced. A separate postcompletion verify also passed.
- Supplementary independent arithmetic check confirmed exact registered horizon/fold/arm topology, nonoverlap, fee-hurdle calculations and all 88 completion artifact hashes.
- Original source/runtime/TRAIN data and parent fingerprints checked. No holdout access, production edits, live trading or duplicate training.
- Independent reviewer delivered no-blocking-findings review before launch, with logs kept outside hashed outputs. Its final agent turn subsequently hit a usage limit; do not describe that final turn as successful. Suggested topology verification was completed independently after the run.

## Next decision

Another 2M PPO batch with the same setup is not supported. Further work should be one explicitly bounded diagnostic of representation/sample design, rather than repeatedly adjusting entropy, reward scaling or costs. The current sparse training anchor scheme (stride47) and unconditional direction forecasts remain limitations; testing a denser, purged training schedule against the same fixed scoring windows is a possible next comparison. A single-day order-book sample is insufficient evidence that adding order-book features will resolve multi-year signal weakness. No such next experiment has been launched here.

No user command is needed to finish this study. For audit only:
`python experiments/fixed_horizon_signal.py verify --out versions/version4.24_fixed_horizon/20261001T184248Z`

Reproduction into a fresh preserved directory: `python experiments/fixed_horizon_signal.py run`.
The collector heartbeat remains paused.
