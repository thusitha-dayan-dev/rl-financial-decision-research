# v4.56: end-of-TRAIN candidates prepared

Completed data-use inventory and six multioutput Tree60 fits (12 scalar
estimators). Existing recipe and inner threshold rule unchanged. Both decisions
were saved before final refits. No validation/test outcomes were loaded.

| Horizon | Selected margin | Inner trades | Inner net at 1bp crossing | Inner net at 5bps crossing | Final TRAIN labels |
|---|---:|---|---|---|---:|
| 1h | 20bps | 150 / 33 | +1777.70 / +842.53 | +577.06 / +579.04 | 26577 |
| 4h | 40bps | 92 / 26 | +469.12 / +982.48 | -264.42 / +775.11 | 26575 |

Net is summed fixed-notional bps with 5bps taker fee per leg and historical
funding. These inner outcomes SELECT the threshold and are not confirmation.
The negative stress-cost 4h inner window remains reported. Existing selection
requires positive net and20trades in both inner windows at1bp crossing; it was
not retrospectively tightened or loosened using stress results.

Both candidates qualify for the predefined next development-transfer test.
This does not override the failed v4.53/v4.55 screens. Final labels exit at
indices132933/132935, strictly before TRAIN length132938. Final models use the
full eligible TRAIN prefix, not a hand-picked winning earlier checkpoint.

Metadata-only inventory confirms prior reports classify validation as previously
used PPO development data. Existing protected test is documented as structurally
validated, with no performance evaluation in reviewed records; those records
are not an exhaustive historical access audit. September's separate funding
confirmation gate remains closed. See data_inventory.json and
confirmation_boundary.md. Protected outcomes were not opened.

Four focused tests and full295-test suite passed. Tests cover causal membership,
feature ordering, real synthetic six-fit execution, decisions before final
fits, exact no-refit/byte-identical replay and tampering. Independent review
verified all23output hashes,6direct source pins, all6model settings/shapes,
final memberships/probes and recomputed thresholds. 240independent scalar
component checks and exact real-data artifact replay passed.

Five-hour/20-minute cooling checks are present; no rest was due on this short
run. Joblib/NumPy deprecation warnings occurred; no test failed. No production
configuration, collector or reserved dataset was changed.

Next: the separately frozen v4.57 one-time development-validation comparison,
not a new PPO batch. Replay preparation without fitting:

```powershell
python experiments/tree_candidate.py verify
```
