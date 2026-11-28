# Original-path probabilities — complete

Three frozen original signal sampled streams reproduce every saved ledger/action
and observation hash exactly. Policy and normalizer state unchanged. No training.
Independent audit verified24576distributions/actions,384opportunities and12worst
blocks. Combined37.027006seconds below600. No repeated inference required.

| Seed | NONE entries | HOLD argmax among those | Wrong argmax among those | Mean HOLD probability on NONE | Overall argmax accuracy |
|---|---:|---:|---:|---:|---:|
| 42 | 32 | 32 | 0 | 49.047% | 100.000% |
| 43 | 30 | 27 | 3 | 43.504% | 96.875% |
| 44 | 26 | 26 | 0 | 42.799% | 98.438% |

85of88 NONE entries had HOLD as argmax (96.59%). In the two failed worst episodes,
six of seven NONE entries were sampled against a HOLD argmax. The remaining
seed43 entry had pLONG0.40436 versus pHOLD0.37290: not every loss is sampling
against a correct highest-probability action. A HOLD argmax with probability
43%-49% still leaves substantial total LONG/SHORT mass. Sampling follows the
saved probabilities and original RNG exactly, not a sampling-code mismatch.

This does not show what a deterministic policy would earn on sampled histories:
changing actions changes account/recurrent state. It does not identify entropy
causally. The evidence does justify one conditional entropy0 fit under the new
entry-only actor objective. This completes the observed2x2 design using pinned
v483(full actor,.03),v485(full actor,0),v487(entry actor,.03), plus proposed
v490(entry actor,0). Keep all other settings/initial weights/paths/budget/gates.
Report all3seeds and null controls; conditional effects and descriptive paired
interactions only. No2Mtraining or market promotion yet.

Two new focused tests passed. Independent pre-run review cleared capture wrapper;
full distribution-domain check added before run. Post-run checker uses independent
raw array arithmetic/RNG reconstruction, no main summarizer. No independent
policy-forward or execution reconstruction. See [receipt](independent_review.json),
[results](results.json), [protocol](protocol.md). Previous evidence remains pinned.
