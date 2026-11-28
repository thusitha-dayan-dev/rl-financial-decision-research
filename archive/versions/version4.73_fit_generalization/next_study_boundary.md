# Next-study decision boundary

This turn completed the authorized frozen-model apparent-fit comparison. No
additional training study is running or required from the user.

Recorded prior studies checked before choosing a new intervention:

- v4.60: fixed365-day recent history versus expanding history failed its gates;
  this used an earlier gross/funding Tree60 recipe, not the present direct-net
  mean recipe. Do not repeat it or claim every drift remedy has failed. Its
  README still records an unavailable independent reviewer; this turn did not
  silently mark that historical review complete.
- v4.48: fixed standardized-feature bounding for Ridge improved errors slightly
  but failed trading gates. This is not a tree-depth or tree-L2 intervention.
- v4.65: fixed constrained affine forecast calibration was already tested and
  failed its trade-support/return gates. Do not search shrinkage coefficients.
- v4.26: increased sampling density was already tested under fixed hyperparameters;
  effective regularization and overlapping labels limit its causal interpretation.

The present twelve saved estimators show some apparent fitting but all have
negative later MSE skill. This supports prioritizing transfer/generalization over
unmotivated model growth; it does not establish which remedy works. No controlled
neural-depth comparison has been performed here.

A distinct, bounded future intervention could reduce the tree interaction
capacity (one predeclared max_leaf_nodes setting, all other choices fixed) on
the same direct-net target, rather than changing neural layers, training windows,
features and loss together. Such a study would require its own frozen budget,
paired baseline identity checks, train/calibration/outer error comparison and
both-cost economic evaluation with sufficient fold-level support. A better
training score alone or lower activity/HOLD alone would not count as improvement.
This is a candidate design direction, not an implemented or successful fix.

Do not infer profitability from a new reused-TRAIN winner. Independent data
eligibility and all original protected-outcome gates remain separate requirements.
No new threshold, seed or window sweep is authorized by the result itself.
