# Conditional entropy comparison under entry-only actor loss — complete

All six fits and independent verification are complete. Entropy0 is rejected:
all three signal gates fail. See [conclusion](conclusion.md) and [review](review.md).
No new run is pending.

Prepared after the completed [original-path probability diagnostic](../version4.89_original_probabilities/conclusion.md).
That study found85of88NONE entries sampled against HOLD argmax. The [protocol](protocol.md)
tests whether removing the entropy bonus helps under the corrected entry-only
actor surrogate. It does not assume entropy is the cause or promise profit.

Only ent_coef0.03->0 changes from v487. Six fresh65536step synthetic fits,
signal/null x seeds42/43/44, same initialization, paths, costs and original gate.
The existing v483/v485/v487 cells support descriptive factorial interactions;
the runner checks their pairings before spending the training budget.

The independent pre-run review was interrupted by a usage limit on the prior
turn and resumed after the user's continue instruction. It must be completed
before launch; no review is skipped. See progress.md for the actual run state.

Run commands from the project root (never launch a duplicate):

```powershell
python experiments/entry_entropy_comparison.py run
python experiments/entry_entropy_comparison.py verify
python scratch/v490_independent_review.py
```

The numeric audit runs once only after successful registered completion.
Combined7200active-second cap includes independent review; no2Mbatch, automatic
incomplete-run resume or overwrite. Existing5h/20min cooling threshold cannot
be reached within this cap. No production changes, market rows, collector
restart, protected test/September access or live orders.

Preserve all prior artifacts. Old root guidance is stored exactly in baseline/.
After completion, verify six model/normalizer pairs and94artifacts, reconcile
48new streams/18references/12matched baseline streams plus24historical factorial
streams, explain both conditional and interaction results, report failed gates
unchanged, update guidance and seal the report. No profitability inference from
synthetic success. Follow up at observed ETA+10minutes without frequent polling.
