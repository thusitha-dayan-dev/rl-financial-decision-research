# v4.52 current60/current62 input comparison

Implements the approved, frozen v4.51 comparison_design.md. Exact v4.50
targets/windows/costs/baselines, 54 new paired-output Ridge models. No collector,
production changes, protected holdout access or additional hyperparameters.
Both new arm decisions persist before any outer model/prediction/outcome load.
This applies to stage-specific saved results and evaluation, not loading the
underlying TRAIN file into memory. A pinned topology.json contains only the
pre-existing horizon/fold/start/end metadata. Parent result rows are loaded
solely for parity after every new decision has been persisted and evaluated;
they are never an input to inner threshold selection.

Fail-closed interpretation of missing data: existing historical TRAIN uses
32-bar (8-hour) settlements. Rate history older than 8 hours is unavailable;
any such requested feature row rejects the run, rather than silently forward
filling indefinitely. First-known-event delay is one full 15-minute candle.
This validates the inherited dataset convention, not future exchange schedules.

Save full62 input values and source-event indices for all27 stages, training
targets/permutations, model pipelines, forecasts, actions and complete results.
Replay current60 saved G/F models and baselines exactly without refitting.
Verify raw funding slices and independent execution ledgers at both costs.
One CPU thread; five-hour/20-minute cooling if needed. Refuse output overwrite.
