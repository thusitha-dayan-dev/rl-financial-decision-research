# v4.50 funding-target controlled comparison

Implements the frozen v4.49 comparison_design.md without changing its screen,
features, folds, thresholds, targets, budget or execution assumptions.
54 new Ridge funding fits; reuse 27 saved aligned REAL gross models/forecasts.
Three matched arms: cost-aware gross, learned net, funding-label shuffle.
Legacy gross-gate results are contextual only. TRAIN only; no protected holdout,
new collection, PPO training, production change or live orders.

All three arms finish inner selection and persist their decisions before the
outer stage starts for a fold. Actions use predicted net under 1bp crossing;
the same actions are scored under 1/5bps crossing and 5bps taker fees per leg.
Use original funding cash precision and scheduled-boundary convention.
Save all target/prediction/membership arrays and models. Replay after reload,
verify affine coefficients, exact parent forecasts and independent ledgers.
Run only after focused/full tests and independent review. No output overwrite.
One CPU thread; five-hour/20-minute cooling if necessary.
