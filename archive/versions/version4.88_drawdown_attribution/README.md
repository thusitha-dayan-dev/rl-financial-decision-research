# Drawdown attribution — complete

All12 original final streams/384episodes analyzed. Three signal sampled streams
replayed with exact saved actions, all ledger fields/starts/path hashes matched.
No training or market rows. Independent review passed:384 original opportunity
labels and246 raw trades reconciled; combined27.663462active seconds below600.

| Seed | Max DD% | Peak to trough loss | Gross loss | Fees | Signed funding paid | Unrealized delta | Episodes>1% |
|---|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0.897652 | 89.765194 | 78.317780 | 5.980222 | 0.236400 | -5.230800 | 0 |
| 43 | 1.245487 | 124.548722 | 117.157946 | 7.150357 | 0.240389 | 0.000000 | 2 |
| 44 | 1.658178 | 165.817837 | 155.837708 | 9.500892 | 0.479181 | 0.000000 | 2 |

Seed43 worst episode (fourth episode/env5, zero-based) has three NONE entries,
all losses, plus one missed directional opportunity. Seed44 worst episode
(fourth/env3) has four NONE entries, all losses. Both worst peaks are initial
10000 equity and troughs are step196. Gross trading losses contribute about94%
of each loss; fees/funding account for the remainder. Seed42 is a useful control:
its trough at194 includes unrealized entry loss on a correct trade that later
wins. Do not assign an entire block's final loss/profit to a trough inside it.

Across original sampled paths, NONE-entry counts32/30/26; wrong-direction3/3/4.
These differ from v487 matched-path counts38/38/37 and2/1/2 because paths differ.
The registered1%gate remains failed; no post-hoc relaxation or promotion.

Next: a bounded frozen-policy probability replay on these ORIGINAL three signal
sampled streams, with exact original sampling RNG/actions/observation hashes,
weights and normalizer preserved. Determine whether NONE trades were sampled
against a HOLD argmax or represent systematic argmax errors, and inspect class
probability mass. No fit or entropy change yet. This does not identify entropy
as a unique cause; it narrows which subsequent comparison could be justified.

Independent review fixed two pre-run gaps: saved-start validation and prior
report hash validation. Four new tests and seven bridge regression tests passed.
NumPy scalar serialization found during smoke was repaired before registered run;
red logs preserved. Main26.864003s; independent0.799459s. Accounting residual up
to0.00067549units is within registered float precision tolerance. No independent
OHLC-to-execution reconstruction. See [receipt](independent_review.json),
[protocol](protocol.md), [results](results.json). Pinned previous files unchanged.
