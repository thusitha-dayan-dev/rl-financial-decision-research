# v4.51 — next step selected: causal funding inputs

Completed a no-fit input-availability and prior-work audit. Recommended next
implementation: current60 versus current62, adding only a past settled rate
and age since that known settlement, with a full candle publication delay.

Why this is new: v4.50 changed what was predicted, but used the same60 inputs.
The stored funding rate is excluded from those inputs. v4.30/32 was a fixed
event rule, not this matched learned feature comparison. Neither failure
answers whether a causally available funding feature improves these models.
This is a testable hypothesis, not an identified profit-restoring code bug.

Evidence: TRAIN132938 rows/4155 funding events, current60 contains no funding
column, all27 stage memberships have valid past funding input. Maximum absolute
score z-values relative to their training stages: rate4.4924, age1.6790.
Synthetic boundary and real-data future-prefix checks pass. 300 v4.50 artifacts
and recursive source/data/runtime pins verified. No new market fits, outcome
screening, download, protected test reads or production changes.

[comparison_design.md](comparison_design.md) fixes the planned54 new
multioutput fits, exact shared rows, retained costs, causal selection,
baselines, shuffled control and stopping rule. No new live collection is
needed. Runner implementation and model execution are the next stage;
they have NOT happened in this version.

Audit replay only:

```powershell
python scratch/v451_funding_input_audit.py --verify
```
