# v4.26 phase-balanced dense sampling — completed

Accepted run: 20261001T192711Z. Completed 2026-10-02 Asia/Colombo. The authorized density experiment is finished; no user command is needed.

## Main conclusion

Increasing phase-balanced training rows from stride47 to stride5 improved raw forecast MSE in 17/18 real model/fold/horizon cases and improved the fee-only hurdle in 13/18. Training sampling density therefore mattered for these supervised recipes. But none of the six model/horizon combinations passed the signal screen or had positive fee-only hurdle in every fold. This is measurable improvement, not a profitable strategy.

Only 3/18 real cases were positive after taker fees alone. Two had positive MSE skill relative to their own training-mean forecast, up from zero in sparse v4.24. Funding, crossing and fill feasibility are omitted from the fee hurdle. Both training and evaluation remain exploratory TRAIN data.

## Corrected result

Values are mean signed gross close returns minus entry/exit taker fees, in bps per scoring window. They are NOT account return percentages or portfolio profits.

| Horizon | Model | Fold 1 bps | Fold 2 bps | Fold 3 bps |
|---|---|---:|---:|---:|
| 1 hours | ridge | -8.954 | -9.353 | -9.557 |
| 1 hours | combined301_tree | -8.752 | -8.441 | -9.258 |
| 4 hours | ridge | -5.446 | 0.182 | -7.422 |
| 4 hours | combined301_tree | -3.202 | -4.840 | -6.977 |
| 12 hours | ridge | -14.364 | 1.743 | 3.390 |
| 12 hours | combined301_tree | -24.796 | -3.041 | -7.794 |

12h Ridge is the only combination that improves both MSE and fee hurdle in every fold relative to sparse sampling. Its fee hurdle is still -14.364 / +1.743 / +3.390 bps. In fold3 its shuffled control achieves +4.874 bps, so the positive result does not isolate a learned edge. No horizon is selected for deployment.

Full IC, gross returns, raw MSE, mean-relative MSE skill and fee-hurdle comparisons for every real and shuffled arm are in full_comparison.md. Machine-readable outputs remain in the immutable accepted run directory.

## Sampling defect found and corrected

The initial v4.25 stride4 choice sampled only one hourly phase. At the fold1 training phase the transformed 1-h_close feature has std 2.509e-8, while scoring observations range about -0.051..0.047. The fitted Ridge scaler generated huge standardized values and one feature contributed ~80063 bps. This was a defect in the newly introduced diagnostic, not a discovered original PPO bug. Original stride47 samples already cycle through hourly phases.

v4.25 source and results are preserved, marked confounded in its README, with saved evidence in sampling_issue.json. Corrected stride5 was chosen for phase coverage before fitting, not to optimize returns. Five is coprime to 4/16/96 bars; each finite training prefix covers hour/4h/day phases with counts differing by at most one. Exact scoring observations and targets remain identical to v4.24. In corrected fold1 h4 Ridge, 1-h_close scale is 0.005308 instead of 2.509e-8.

## What changed and what stayed fixed

Training anchors increase from about1555/1979/2404 to about14617/18602/22588 rows (exact counts vary with horizon). This adds roughly9.4x rows from the same history, not independent market regimes. Long-horizon training targets overlap. Fixed numeric Ridge alpha and tree min-leaf counts imply different effective regularization with sample size; this is a sampling intervention at unchanged hyperparameters, not an isolated estimate of independent-data benefit.

Features, targets, horizon set4/16/48, paired shuffles, original three fold boundaries, nonoverlapping scoring indices, threshold and model hyperparameters stayed fixed. Models/scalers fit only endpoints strictly before the scoring start. No validation/test evaluation, production edits, new PPO run or live orders occurred.

## Verification

- Full suite:153 tests passed, including phase-coverage, strict-purge, scoring-parity rejection and all-fold regression checks.
- Independent read-only review found no blocking issue in the corrected experiment.
- All36 saved models reloaded with exact prediction/metric/comparison reproduction.
- Exact sparse scoring parity, topology and phase counts verified.
- All94 completion artifact hashes verified; near-constant diagnostics independently recomputed for all9 horizon/fold sets.
- Readable metric supplement stored outside the immutable run directory, addressing the earlier reporting gap.

## Research decision

Use phase-balanced sampling in further supervised diagnostics. Do not deploy this signal or simply scale up PPO based on this result. Across v4.22–v4.26, modifying costs, relabeling, removing native exits and adding dense samples has not demonstrated stable fee-covering edge. Further research should explicitly redesign or test the proposed economic signal and when to trade, with a prespecified limited protocol; repeatedly adjusting training settings is not a supported path to guaranteed profit. Current results do not prove that all future models or features must fail. No additional experiment has been started beyond this completed correction.

For audit only: `python experiments/phase_balanced_density.py verify --out versions/version4.26_phase_balanced_density/20261001T192711Z`.
Reproduction command: `python experiments/phase_balanced_density.py run` (creates a fresh attempt; not needed now).
Collector heartbeat remains paused.
