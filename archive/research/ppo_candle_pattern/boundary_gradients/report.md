# What offsets correction of premature entries?
   
At update 2,560 the six synthetic actors all wrongly entered on the same 36 fit charts in the preselected band. These are four related charts per group, nine groups in total. All 36 supplied a correction toward WAIT when measured together. In every actor, the profitable examples supplied an opposing raw contribution on those same 36 charts. The remaining no-edge examples usually supported WAIT. For best-side seed 43 both other partitions instead favored ENTER and the full raw gradient slightly reversed direction.

| Target and seed | Error rows | Other no-edge | Profitable | Full raw | Error-only Adam (pp) | Full Adam (pp) |
|---|---:|---:|---:|---:|---:|---:|
| summed 42 | -4.849 | -1.600 | 6.242 | -0.207 | -0.4220 | -0.00041 |
| summed 43 | -6.330 | -0.274 | 6.510 | -0.095 | -0.5555 | -0.00041 |
| summed 44 | -5.780 | -0.797 | 6.422 | -0.154 | -0.5177 | -0.00042 |
| best_side 42 | -4.713 | -3.954 | 8.265 | -0.401 | -0.4072 | -0.00453 |
| best_side 43 | -8.593 | 0.763 | 7.967 | 0.136 | -0.6119 | -0.00047 |
| best_side 44 | -8.027 | -0.639 | 8.614 | -0.052 | -0.5638 | -0.00138 |

Raw columns are first-order changes of the mean entry logit per unit negative gradient, with each loss component divided by 256. The three components sum to the raw full-batch result. Adam columns are percentage-point changes in mean entry probability for the focused fit charts under one hypothetical next step, incorporating saved moments, the native 0.5 gradient-norm clip and coupled weight decay. Magnitudes across the raw and Adam columns have different units.

All six full Adam steps slightly reduced the average entry probability of the focused fit charts. Zero of their 36 decisions changed for any actor. On the previously saved mirrored grid, full Adam changed zero premature decisions for each actor. Error-only Adam corrected one or two grid decisions per actor, and zero focused fit decisions. Best-side seed 43 had a tiny increase in mean entry probability on the erroneous grid cases even though its focused fit mean decreased. The error-only scenario preserves the full-batch denominator and the same earlier moments. Its difference from the full scenario is conditional on those moments and clipping.

![Gradient and Adam predictions](pressure.png)

**Decision.** The full-batch signal at these six endpoints largely cancels the correction needed near the planted boundary. One endpoint had a small raw reversal. Shared actor weights let pressure from profitable rows raise the entry score on losing rows. This local result identifies a mechanism for slow correction on the fixture. It cannot quantify the original BTC loss or predict the effect of permanently reweighting training. If testing an intervention, the relevant tradeoff is improved boundary WAIT on unseen paired charts together with preserved profitable ENTER, at equal update budget. No market change follows from this measurement.

Internal checks verified checkpoint and fit-input hashes, exact start probabilities on fit and grid, full-gradient additivity, fit/grid probability changes and action flips from saved arrays. Six frozen endpoints, zero recorded optimizer steps, zero environment transitions. The BTC prior-day re-entry conclusion stays closed. [Protocol](plan.md) · [Saved results](output/results.json).
