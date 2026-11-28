# v4.47 — prior-work review and bounded-feature comparison design

Requested work completed: compare the proposed normalization/representation
direction against prior work, measure whether the mechanism exists in historical
TRAIN, and specify one controlled next experiment. No new model fit, threshold
selection, collector restart or protected dataset evaluation in this version.
The proposed experiment has NOT been implemented or run.

## What is already covered

| Prior work | What it addressed | Why it does not answer the new question |
|---|---|---|
| v4.11 normalization sensitivity script | Reward-stream running variance, discount and synthetic episode reset | Reward scale, not fold-standardized supervised inputs; script was read, not rerun |
| v4.12 matched policy probe | Early/final PPO normalization-statistic swaps | Policy normalizer drift, not a freshly refitted bounded Ridge representation |
| v4.16 feature context | Risk61, lagged history300 and combined301 vs current60 | Additional inputs, not bounding each learned standardized feature |
| v4.25–26 sampling repair | Stride4 phase aliasing caused near-constant training feature scaling; stride5 fixed it | Sampling phases already corrected; do not repeat that defect or attribute it to original PPO |
| v4.42 target alignment | Aligned delayed labels at matched endpoints and costs | Label interval, not feature extrapolation control |
| v4.44 attribution | Error decomposition and saved forecasts vs mean-direction control | No input transform or calibration coefficient fitted |
| v4.45 short L2 sample |60 vs69 inputs on88/131 training rows | Severe small-sample extrapolation observed; does not establish historical normalization failure |
| v4.46 prefix preflight | Economic ceilings and feature support without fitting | Reveals support limits, cannot test whether bounding improves forecast performance |

The environment already clips its transformed market inputs before these
supervised experiments. A subsequent fold-fitted StandardScaler can nevertheless
generate values outside that bound. Bounding AFTER that scaler is a distinct
transformation. It must not be described as a correction to PPO VecNormalize,
which has its own settings and was not investigated in this step.

## Additional feature-only evidence

Using saved aligned Ridge scalers from v4.42, checked nine historical
horizon/fold cases on their original TRAIN scoring rows. Verified fitted means
against original training features. Read array indices only from prediction
archives; no predictions/targets or newly computed performance metrics informed
this probe. Parent outcome summaries were already known from earlier work, so
the overall research is not independent preregistration.

Absolute standardized values exceed5 on only0.16–1.69% of scoring rows and
0.004–0.032% of scoring feature cells. Maxima range6.51–11.39. Training cell
fractions above5 are0.070–0.074%. Leading extremes are mostly transformed
hourly/four-hour OHLC distances, not the same daily-momentum extreme that
dominated one short-capture fold. This argues against treating short-capture
extrapolation as a general explanation for all prior losses.

The narrow experiment in `comparison_design.md` is justified as a limited
sensitivity test of extreme-feature influence, with low expectations of a
large rescue. Even infrequent training extremes can affect fitted coefficients,
but no impact on performance was measured here. Do not call this a discovered
profit-restoring bug or claim that every normalization question is now covered.

Alternatives considered: output recalibration would change threshold decisions
but cannot change a positive-rescaling zero-threshold direction; removing daily
features changes the information set and may overreact to the short sample;
robust/quantile transforms change most observations and conflate more effects.
A single fixed post-scaler bound is the smallest distinct intervention. No grid
of clip levels, additional feature subsets or new live capture is included.

## Completion and next deliverable

The design is fully specified for implementation:108 lightweight Ridge fits,
matched rows and shuffles, old aligned baseline reproduction, chronological
inner selection, exact saved-model replay and independent cost reconciliation.
Collector remains stopped. No run command is advertised because no runner for
this design exists yet. All decisions and stopping rules are documented before
any bounded-feature fit. Existing protected test data remains reserved.

Evidence: `feature_only_probe.json`, `evidence_verification.json`, and
`comparison_design.md`. This is completion of the requested design/audit,
not completion of the proposed training experiment.
