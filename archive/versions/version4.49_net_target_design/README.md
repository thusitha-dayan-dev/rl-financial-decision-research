# v4.49 — net-target proposal audited and revised

Completed the user-authorized prior-work comparison and design. No new market
model was fitted and collector remains stopped. The original suggestion needs
an important correction: with fixed holding endpoints and the same linear
Ridge recipe, simply changing gross labels to net-of-fees labels mostly
re-expresses the same predicted quantity. It is not automatically new learning.

## Verified finding

Under the existing 5bps taker fee, fixed crossing and price-scaled ledger, net
LONG and SHORT are affine combinations of gross price return G and signed
LONG funding cost F. Consequently, Ridge net predictions equal an affine
combination of separately fitted G/F predictions. If F is zero, subtracting
fees/crossing from the predicted G gives the same result as refitting net
labels. This uses the same features, rows, regularization and unpenalized
intercept; it is not a claim about all algorithms or all execution models.

Also, the existing `(predicted LONG - predicted SHORT)/2` reduction cancels
the common cost component. With unchanged price and no funding, both directions
have net -12bps at lower crossing, while that difference is zero. A net-target
experiment must retain both action values when deciding Trade/HOLD.

Checked 18 saved outer horizon/fold/cost ledgers and all 319 parent artifact
hashes. Twelve deterministic synthetic Ridge fits verified direct net fitting
versus component predictions, including matched shuffles and fee-only labels.
These are software/math tests, not 12 market training runs. Full audit repeats
exactly with `python scratch/v449_net_target_audit.py --verify`.

## What differs from v4.23

The previous cost-label experiment used native exits that changed with costs;
949/2828 or 868/2828 exit pairs changed in its cheaper-execution scenarios.
The new proposal fixes all entry/exit endpoints and uses constant fee/crossing
assumptions. Therefore the new algebraic redundancy does not invalidate that
older study. The old study failed its screen and should not be blindly repeated.

## Revised comparison design

The exact specification is [comparison_design.md](comparison_design.md):

- Reuse saved aligned unbounded Ridge gross forecasts from v4.42.
- Compare a cost-aware gross baseline (zero funding forecast) against the same
  baseline plus a separately learned funding-cost forecast.
- Include a paired funding-label shuffle with the SAME real gross forecasts.
- Apply the same net-value Trade/HOLD gate to all matched arms. Keep legacy
  gross-gate results as context so gate effects are not confused with learning.
- 54 new funding fits, fixed historical TRAIN folds/horizons/features, unchanged
  costs and inner-only selection; no new live data, cost grid or PPO batch.

This is exactly the additional target component available under the proposed
fixed-endpoint Ridge net-label design. It does not promise funding is predictable
from existing features or that the added predictor will improve PnL. The benefit
of this audit is avoiding a redundant fee-only batch and making the actual
learning/decision changes separately interpretable.

No market comparison runner has been implemented yet. The current deliverables
are verified algebra/prior-work audit and a fixed comparison specification.
No user training command is needed at this stage. Original PPO profitability
remains unestablished; this is not a discovered profit-restoring code bug.
