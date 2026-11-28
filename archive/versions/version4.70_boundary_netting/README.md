# Fixed-exposure order netting: costs matter; no viable candidate established

The registered no-fit comparison is complete. Netting same-boundary opposite
orders removes substantial modeled turnover while retaining exactly the same
interval exposures, gross returns and funding. Both original policies still
lose at stress costs. The calibrated policies are positive in pooled totals,
but have too few position episodes and fail every frozen viability screen.
No production model, PPO environment, reward or trading setting changed.

## Pooled results

Units are summed constant-notional basis points, not account return percentages.
Crossing is 1/5 bps per leg, in addition to 5 bps taker fees and signed funding.
Same forecasts, directions, interval quantities and holding exposures in both arms.

| Horizon | Forecast | Crossing/leg | Separate trials net | Netted orders net | Saving | Active intervals | Position episodes | Same-side boundaries |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1h | Original | 1 | -7,330.834 | -1,717.884 | 5,612.950 | 644 | 174 | 470 |
| 1h | Calibrated | 1 | -186.270 | 184.893 | 371.162 | 45 | 14 | 31 |
| 1h | Original | 5 | -12,482.607 | -3,127.690 | 9,354.917 | 644 | 174 | 470 |
| 1h | Calibrated | 5 | -546.411 | 72.193 | 618.604 | 45 | 14 | 31 |
| 4h | Original | 1 | -4,728.155 | 728.501 | 5,456.656 | 725 | 268 | 457 |
| 4h | Calibrated | 1 | 1,892.563 | 2,464.163 | 571.600 | 82 | 34 | 48 |
| 4h | Original | 5 | -10,528.315 | -1,433.889 | 9,094.426 | 725 | 268 | 457 |
| 4h | Calibrated | 5 | 1,236.767 | 2,189.433 | 952.666 | 82 | 34 | 48 |

## Chronological fold results at stress cost

| Horizon | Forecast | Fold | Netted net | Active intervals | Position episodes |
|---|---|---:|---:|---:|---:|
| 1h | Original | 1 | -3,366.829 | 465 | 102 |
| 1h | Calibrated | 1 | 0.000 | 0 | 0 |
| 1h | Original | 2 | 438.717 | 95 | 48 |
| 1h | Calibrated | 2 | 5.749 | 10 | 6 |
| 1h | Original | 3 | -199.578 | 84 | 24 |
| 1h | Calibrated | 3 | 66.444 | 35 | 8 |
| 4h | Original | 1 | -1,532.684 | 487 | 151 |
| 4h | Calibrated | 1 | 1,062.193 | 63 | 26 |
| 4h | Original | 2 | 170.787 | 132 | 73 |
| 4h | Calibrated | 2 | 0.138 | 1 | 1 |
| 4h | Original | 3 | -71.992 | 106 | 44 |
| 4h | Calibrated | 3 | 1,127.103 | 18 | 7 |

## Interpretation and decision

For the original 4-hour signals, stress loss falls from -10,528.315 to
-1,433.889 bps, a 9,094.426 bps modeled saving. At lower crossing that arm
becomes positive in aggregate, but the stress result and weak folds remain.
This isolates a substantial turnover cost in the independent-trial benchmark,
not an extra predictive signal or proof that the original RL policy suffered
the same execution pattern. The PPO environment already preserves open
positions; it is not patched by this experiment. Separate fixed-horizon
trials were a deliberate benchmark, not a proven production accounting bug.

The calibrated 4-hour stress total improves from +1,236.767 to +2,189.433 bps.
Its 82 active intervals are only 34 contiguous position episodes: 26/1/7
across folds. The calibrated 1-hour total changes from -546.411 to +72.193
bps, but its 45 active intervals are only 14 episodes: 0/6/8. These pooled
sign changes must not conceal sparse/absent support. Episodes also remain
temporally dependent; they are not an asserted independent sample size.

All four descriptive screens fail: positive net at both costs in every fold
and at least 20 position episodes per fold were required before results.
Neither this screen nor the original v4.65 gate is relaxed. No protected
data is opened, no model promoted and no extra 2M batch is justified.

Close this fixed comparison at its registered budget. Its useful design
lesson is to model target exposure and charge actual quantity changes if a
future strategy uses persistent positions. Do not count the same continuous
position as many independent round-trip trades. A future candidate with
different entry/continuation decisions would need its own causally specified
development test; this audit did not implement or validate such a policy.

## Accounting and execution limits

At a shared boundary, remove only matched quantities from opposite orders.
Residual resizing, first entry, last exit, reversal and gaps retain costs.
Reconstructed explicit signed orders match both the saved separate-trial
costs and the cancellation formula. Gross and funding are unchanged exactly
in the component arrays. No forecasts were refitted or reselected.

Credits for both removed legs are attributed to the following interval.
An attributed interval cost can therefore be negative; actual order fees
and pooled costs remain nonnegative. Saved cumulative interval drawdowns
are not account mark-to-market risk or realized position-episode drawdowns.
Fractional quantities, modeled price crossings and atomic same-time netting
remain idealized; lot sizes, order latency and venue fills are not verified.

The existing historical data and candidates have been repeatedly researched.
This is development evidence, not independent confirmation, statistical
significance, confidence of profit, or an actual account-return estimate.

## Verification

Six focused tests and the full 352-test suite passed (55.966 seconds for the
full suite). Initial tests failed before implementation; constant-price,
quantity-resizing, flips/HOLD/gaps, input rejection, explicit order parity,
synthetic full execution/replay, tamper and overwrite cases are covered.
All 24 fold/arm/cost cases reconcile to saved baseline components and explicit
orders. Exact result/array replay passed, with three output artifact hashes
and 37 direct source/parent pins. No fits or raw market rows were required.
Existing joblib/NumPy deprecation warnings are retained in the full-suite log.
Independent pre/post-run review is recorded in review.md.

No training command is required from the user. For verification only:
`python experiments/boundary_netting.py verify`
