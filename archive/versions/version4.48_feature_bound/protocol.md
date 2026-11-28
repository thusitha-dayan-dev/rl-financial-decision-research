# v4.48 bounded Ridge comparison

Implements the accepted v4.47 `comparison_design.md` without changes to its
features, rows, target alignment, clip level, hyperparameters, thresholds,
costs, fit budget108, parent parity requirements, screen or stopping rule.
Refer to that pinned design for the complete specification.

Runner: experiments/feature_bound.py. Separate immutable output registered_run.
Tests: tests/test_feature_bound.py plus inherited target-alignment, feature,
sampling and cost tests. Bound uses serializable sklearn FunctionTransformer
with NumPy clip[-5,5], between fold-only StandardScaler and Ridge(alpha10).
No changes to pinned parent modules, production environment or PPO config.
Collector remains stopped. No protected validation/test performance accessed.

Progress ledger: tests first failed on missing module; implement and verify
synthetic contracts, obtain read-only review, then one market attempt. Failures
must be preserved; implementation defect repairs are not new parameter trials.
Replay all108 saved models and54 unbounded parent-prediction cases, all outer
metrics/decisions and144 scalar selected/zero ledgers. Verify final hash manifest
after completion in addition to the pre-completion replay.
