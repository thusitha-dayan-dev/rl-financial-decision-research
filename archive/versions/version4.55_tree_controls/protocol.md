# Frozen Tree60 timing/exposure controls

Authorized bounded extension of the v4.54 no-fit audit. Freeze this before
generating any control returns. Both horizons (4 and 16 fifteen-minute bars),
all three TRAIN outer folds, both crossing costs (1/5bps per leg), unchanged
5bps taker fees and historical funding. Preserve all parent sources/results.
No fitting, protected data, threshold search, collection or orders.

Use exactly the parent outer opportunity grid and selected Tree60 actions.
Trades have identical horizon and delayed entry/exit; grid must be nonoverlapping.
Strata: fold x UTC decision calendar month x causal trailing-24h up/down/flat
x high/low volatility. Use v4.54 regime definitions and pre-fold calibration.
These condition on market exposures known at the decision, not future returns.

Two fixed control families, 2000 draws each, master seed 20261004:
1. timing_direction: uniformly permute LONG/SHORT/HOLD labels within each
   stratum. Preserves exact counts of each direction, duration and signed
   exposure in each stratum, while changing timing and direction assignments.
2. direction_only: uniformly permute LONG/SHORT labels only among selected
   entries within each stratum. Holds exact timing fixed. Strata containing
   only one direction cannot move; report this limitation explicitly.

Include identity permutations naturally; never reject weak/duplicate draws.
Use independent deterministic streams per horizon/fold/family via SeedSequence
([master_seed,horizon,fold,family_number]). Same draw actions at both costs.
Save all draw actions (compressed), opportunity indices and stratum labels,
and all fold/draw/cost net totals. Verify exact stratum action counts for each
draw; preserve HOLD folds. Report fraction of movable opportunities and selected
trades, mean changed labels, and stratum counts. No opportunity outside TRAIN.

Reconstruct all opportunity costs independently using existing payoff builder,
reconcile frozen ledgers and v4.54 observed totals; independently scalar-check
first/middle/last opportunity per fold/side/cost. No model loading required.

Report observed net, control median/5th/95th percentiles, observed-minus-median,
fraction of controls >= observed (ties included), positive fraction, and
observed top5-winner-omitted total versus identically computed controls. Pool
draw index across independent fold streams, retaining all fold rows. Units are
fixed-notional sums of trade bps, not compounded account returns. No-trade folds
are reported as such, not successful or failed directional tests.

Fixed descriptive interpretation: retain a horizon as a stronger exploratory
lead only if observed net is positive and strictly exceeds pooled 95th percentile
for BOTH families and BOTH costs, every active fold beats its control median
for both families/costs, and each active fold/family has movable selected trades.
Otherwise report which criteria fail; this does not discard all possible edge.
Report top5-omission evidence separately; no extra pass gate or tuning.

This is a conditional reference distribution, NOT a calibrated significance
test. Permutations preserve stratum counts, not serial clustering/intertrade
spacing or all market exposures. The family can have little power where
direction labels cannot move. Reused TRAIN and post-result Tree60 selection
prevent out-of-sample inference. Parent screens remain failed regardless.
Even a favorable result can only inform a separately designed confirmation.

Tests before implementation: exact per-stratum counts, fixed timing for
direction-only, deterministic draws, no-trade/immobile behavior, literal
both-side payoff/tail metrics, tied reference ranks, invalid inputs,
synthetic orchestration replay and artifact tampering. Full suite, replay and
independent review before completion. Refuse output directory overwrites.
