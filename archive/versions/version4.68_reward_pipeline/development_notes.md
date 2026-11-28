# Audit development notes

The first focused execution passed the reference GAE unit check and reached the
summary after both actual update/replay checks, but failed in both integration
cases with a shape error: recurrent sampling had flattened buffer advantages
from (32,4) to (128,1) before report arithmetic used the original layout.
This is a new audit-harness defect, not a discovered reward/training defect.
The correction computes and preserves collection-layout checks before sampling.
Synthetic OHLC ranges were also made consistent with both open and close before
the accepted run. No historical results or production code were edited.
