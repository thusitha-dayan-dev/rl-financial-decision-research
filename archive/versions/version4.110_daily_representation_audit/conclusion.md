# Current Futures daily representation result

2026-10-14. Registered zero-fit audit completed with exit0 in5.69seconds. Independent final result review pending. No production feature/data/model changes.

## Main finding

Current daily EMA trend magnitude is substantially collapsed before MarketVecNormalize. The final normalizer does not restore those distinctions and does not introduce additional ±5 clipping on either audited trend channel in any of the four registered partitions/threeON seeds. This is a representation limitation, not proof of predictive edge, a reward bug or the cause of negative PPO returns.

## Reconstruction and lineage

48 exact hash-verified local source containers produced135456 allowed15m closes from2019-12-31 through2023-11-10 23:45. After completed-day resampling and availability shift,1385 unique daily reference bars map to132938 currentTRAIN decisions. Both daily ema_cross and dist_EMA_50 reconstruct with **maximum absolute error0.0** against stored currentTRAIN, stricter than the registered1e-8 tolerance. Prefix reconstructions at2021-01-01 and2023-01-01 exactly equal full reconstruction through those dates; no reference timestamp is later than its decision.

Original feature_engineering.py digest matches source manifest. Current dataset-builder digest differs; this remains a provenance limitation. Archive identities, two-field exact values and causal availability independently support this narrow reconstruction; they do not certify byte-identical reconstruction of the full original pipeline. The completed legacy audit already established the general phenomenon; this extends it to currentFutures lineage and109 checkpoints only.

## Which values collapse

|Feature / plateau|15m rows|Fraction|Distinct source days|Raw magnitude range|Longest consecutive daily plateau|
|---|---:|---:|---:|---|---:|
|ema_cross at+5|52512|39.5011%|547|+4.5710% to+60.5204%|232days|
|ema_cross at-5|29568|22.2419%|308|-30.5764% to-3.3033%|232days|
|dist_EMA_50 at+5|768|0.5777%|8|+17.5693% to+31.5069%|5days|
|dist_EMA_50 at-5|288|0.2166%|3|-29.5140% to-23.8212%|1day|

EMA gap is(EMA50-EMA200)/(EMA200+1e-10), not a future return. Total EMA saturation61.7431% occurs on855distinct daily reference bars;15m repeats are not independent daily samples. Total dist_EMA_50 saturation is0.7944%, a much smaller issue. Long runs follow complete, consecutive source days and are not a claim that all other policy inputs are constant.

The EMA preclip standardized value reaches-87.15 and+35.08. The source operation divides the persistent trend level by a rolling30-day standard deviation without centering, then hard-clips at5. A stable nonzero trend can therefore saturate when its recent variation is small. The formulas are executed as written; a coding arithmetic error is not established.

## Saved normalizer view

For ON seeds42/43/44, the fit-prefix daily EMA standard deviations after frozen normalization are1.0403/1.0301/1.1145. Final-normalizer clipping for both trend channels is0% in fit and all three later score blocks. Across all15daily fields, the maximum observed final clipping fraction is0.4157% (seed44 fit, daily high). OFF masks every daily channel tozero by design.

The same upstream+5 plateau maps to about+0.75484/+0.63767/+0.63055 under seeds42/43/44; the-5 plateau maps to-2.78286/-2.86524/-3.15965. Different raw trends within a plateau remain identical on that channel. Remaining features and recurrent history may retain related context, so no whole-observation indistinguishability is claimed.

These are frozen final-checkpoint transformations of each partition. Fit-row statistics are retrospective, not a reconstruction of the original online learning inputs; account slots were placeholders and are not reported as market observations. No policy forward pass, outcome association, AUC fit, reward change or training occurred.

## Decision and next boundary

Daily removal failed109 and remains rejected for promotion. Keep the original baseline and saved models. The new evidence supports **designing one narrow representation comparison for daily ema_cross**, retaining daily information and all other channels. dist_EMA_50 and whole-pipeline rescaling should not be bundled without a separate reason: their observed saturation differs greatly.

The next task is a separately reviewed protocol choosing a sign-preserving trend representation from its mathematical/causal properties, with fixed initialization, source warmup, source timing, train-only learned statistics if any, exact control arm, same budget/economics/seeds and unchanged profitability/support gates. Do not choose a transform by trying many against observed PnL, merely increaseclip5, remove daily context, or start2M automatically. This audit selects no new formula and authorizes no model promotion. Whether restoring magnitude improves learned decisions must be tested empirically.
