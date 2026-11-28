# v4.46: stop collection and implement a training-prefix preflight

User authorized stopping the collector and completing the next necessary
work. Preserve the database and unfinished PAPER position; do not record a
paper exit as though it occurred or send any real order. Snapshot before and
after process termination, verify SQLite/raw hashes and replay committed state.

Research implementation: provide a reusable pre-training diagnostic using
ONLY the training prefix. No model fitting, hyperparameter selection, protected
test access, new collection, or retuning of v4.45. Inputs beyond the declared
boundary must not affect the numerical prefix report, including future features
and prices. The pure report helper slices first. The command's input loader
still reads/validates/hashes the full previously researched TRAIN file and
the full saved capture artifact; this is not an end-to-end suffix-validation
invariance claim. No protected validation/test file is loaded.

Economic diagnostic for fixed horizons1/4/16/48 fifteen-minute bars: one-bar
entry delay, then hold h bars. Decisions separated by h+1 bars, anchored at
the stated first row. Only endpoints strictly before the training boundary;
reject intervals intersecting known gaps. Compute exact both-direction costs
at5bps taker/leg and1/5bps crossing/leg, actual funding cash, then compare
future-known best LONG/SHORT with HOLD. This oracle is UNTRADEABLE. A positive
ceiling only means room exists, not that forecasts can capture it. A zero
ceiling identifies a cost-infeasible observed sample, not all future periods.
Do not pick the horizon with the highest ceiling or change a strategy from it.

Feature support: the fixed eligible training-decision rows only; report number
of rows/features, unique values, standard deviations, standardized covariance
participation-ratio effective dimension, and rows per raw feature. Effective
dimension is a covariance description, not independent temporal sample size
or a calibrated minimum-history requirement. Do not invent pass/fail sample
guarantees from these numbers or scale using later rows.

Apply once to the previously used historical TRAIN prefixes at55/70/85% of
the TRAIN file (no validation/test), and to saved v4.45 training prefixes96/144
with their original eligibility. Existing capture prices outside those
training prefixes are not used in this report. Reuse baseline feature order;
run current60 and augmented69 support reports for captured prefixes. Preserve
the old gap exclusions and keep all results, not only favorable horizons.

Historical feature-support rows use first48/stride5, matching the later
phase-balanced v4.26/v4.42 diagnostic recipe, not v4.15's original stride47.
The v4.15 helper is reused only to load the TRAIN environment/feature transform.
Captured support rows use first0/stride1 as in v4.45. In all cases feature rows
have their t+2 endpoint before the boundary. Economic opportunities separately
use first48 for historical/first0 for captured, stride h+1, all valid decisions;
they are not the feature-support subsample or an exact old strategy replay.

Historical funding retains the saved TRAIN dataset's scheduled-boundary
settlement convention. Captured funding uses actual saved event timestamps:
bucket cash into (previous candle close, candle close], preserving exact
entry-exclusive/exit-inclusive treatment even with millisecond offsets.
Use float64 for price/cash arithmetic; this does not restore precision absent
from the originally stored historical float32 prices.

This is engineering instrumentation to inform the NEXT separately designed
experiment, not another signal search. No production trading or PPO training
entry point is changed. Verify prefix invariance, purge/nonoverlap, scalar
funding/fee signs, gap rejection, finite-input handling, no-overwrite, source
and data fingerprints, and exact report replay. Keep the collector stopped.
