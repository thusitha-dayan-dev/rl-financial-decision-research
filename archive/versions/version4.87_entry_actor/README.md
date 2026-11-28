# Entry actor-surrogate controlled comparison — complete

All six fits and independent verification completed. The full gate fails on
sampled drawdown for seeds43/44 despite positive net for all signal streams.
See [conclusion](conclusion.md) and [verification review](review.md). No new run is pending.

User-approved next experiment after [v4.86](../version4.86_entry_updates/conclusion.md).
See the fixed [protocol](protocol.md), [review](pre_run_review.md) and
[progress](progress.md). Parent baseline is v4.83 entropy0.03. This intervention
removes only non-entry actor-surrogate terms, retaining all-valid denominator
and advantage normalization. Entropy/value losses and environment are unchanged.

Six synthetic cells, 65536 steps each: signal/null x seeds42/43/44. No market
rows, protected-test access, live orders, collector restart or production change.
All prior evidence is preserved. Passing would establish only a synthetic
learning result, not market profitability.

Commands from project root (do not launch a duplicate):

```powershell
python experiments/entry_actor_comparison.py run
python experiments/entry_actor_comparison.py verify
python scratch/v487_independent_review.py
```

The numeric audit runs only after successful completion; it refuses to overwrite
its receipt. Combined registered work and independent review have a7200active-
second cap. The unchanged5h/20min cooling threshold cannot be reached within it.
The runner refuses overwrite or automatic incomplete-run resume. Saved policies
can be loaded by the parent for inference; continuation requires EntryActorPPO.

Old root guidance is preserved byte-for-byte in [baseline](baseline/README.md).
After completion, reconcile all saved streams and checkpoints, record the gate
and all-seed deltas, write conclusion/review, seal a report manifest, and pause
the completion heartbeat. Do not equate a local probability gain with learned
economic performance or market profitability.
