# Fixed entropy warmup and decay comparison — complete

All six fits and independent audit completed. Overall gate still fails on
sampled drawdown for seeds43/44. See [conclusion](conclusion.md) and [review](review.md).
No new run is pending; this closes the registered entropy-schedule branch.

User-approved follow-up after [v490](../version4.90_entry_entropy/conclusion.md).
One fixed schedule:0.03 through32768steps, then linear decay to0at65536.
The final update alone uses exactly0; there is no extra zero-entropy plateau
or larger training budget. See the [registered protocol](protocol.md).

Six fresh65536step synthetic fits, signal/null x42/43/44. Primary baseline is
v487constant0.03; secondary is v490constant0. Both retain the same entry-only
actor surrogate. All other settings, initial weights, paths and original risk/
return/trade gates remain fixed. No more schedules will be selected mid-run.

Independent pre-run review and saved-numeric audit are mandatory. Schedule
coefficients are saved for all128updates and checked against the literal rule;
final checkpoint stores coefficient0 plus full definition/history. Base-class
loading is inference-only; do not extend training through an unregistered resume.

Commands from project root, only if no run exists:

```powershell
python experiments/entropy_schedule_comparison.py run
python experiments/entropy_schedule_comparison.py verify
python scratch/v491_independent_review.py
```

Post-run audit executes once after completion. Combined7200active-second cap;
no overwrite, automatic resume,2Mbatch, protected data, market rows, production
edits, collector restart or live orders. Existing5h/20min cooling threshold cannot
be reached. Follow up at observed ETA+10minutes; progress.md records actual state.

If this schedule fails, consolidate the entropy branch and reconsider learning
design rather than start an open-ended coefficient/schedule search. Any passing
synthetic result still needs separate chronological market development evidence.
The current study alone cannot establish a profitable BTC trading model.
