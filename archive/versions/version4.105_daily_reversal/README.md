# v4.105 daily low-volume reversal: NO_GO

One fixed rule, one completed deterministic TRAIN development replay, zero model fits. The predeclared support gate passed; all three economic gates failed. This exact hypothesis is closed. No parameter search, control promotion, PPO retraining or holdout release follows from this result.

## What was new

The rule reverses the preceding completed daily price return only when that day's BTC base volume is below the median of the strictly preceding 30 days. It enters at the next 00:15 UTC close and exits 24 hours later. This daily decision schedule differs from the earlier breakout/reverse controls and funding contrarian tests. Earlier optimizer/reward/entropy diagnoses were not rerun. The uncertainty was whether this fixed daily selection and direction had cost-surviving development evidence.

## Results

All monetary columns are summed fixed raw-entry-reference-notional basis points, **not account percentage returns**. Each trade starts with raw reference notional 1, without compounding. Base/stress crossing is 1/5 bps per leg; both include taker fees of 5 bps per leg and historical funding.

| Fold | Opportunities | Trades | Long/short | Entry weeks | Gross bps | Base net bps | Stress net bps |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 207 | 104 | 53/51 | 29 | -1970.98 | -3193.36 | -4024.90 |
| 2 | 206 | 110 | 64/46 | 27 | -1126.65 | -2458.14 | -3338.54 |
| 3 | 207 | 112 | 56/56 | 30 | -962.69 | -2317.24 | -3213.49 |

Pooled: 326 primary trades over 620 opportunities. Mean net per trade is -24.44 bps at base cost and -32.44 bps at stress cost; mean per calendar opportunity is -12.85 / -17.06 bps. Pooled gross is -4,060.32 bps before crossing, fees or funding. Gross is negative in every fold, so transaction costs alone do not explain this rule's failure. This is evidence about this rule, not a causal proof of the old PPO losses.

Base accounting: gross -4,060.32, crossing 652.05, fees 3,260.25, signed funding cost -3.88 (a small credit), net -7,968.74 bps. Stress net is -10,576.94 bps. Removing the five largest positive stress trades gives -14,045.09 bps. Full closed-trade drawdowns, loss streaks, medians and monthly results are saved in `run/result.json`; closed-trade drawdown does not measure intratrade or margin risk.

All folds satisfy at least 60 trades, 12 epoch entry weeks and 20 trades in each direction. Every fold is negative under both costs. Primary beats unconditional reversal in pooled summed net but loses to HOLD, same-schedule continuation, always-long and always-short under both costs. It therefore fails the frozen economic criteria, without any gate revision.

The same-schedule continuation control has +144.14 bps pooled base net (+0.44 bps/trade), but -2,464.06 bps stress net and -4,251.09 bps base net after removing the top five positive trades. Its small base positive is not a robust candidate and is not promoted. The unconditional reversal arm has different exposure (620 trades); shared calendar denominators do not turn it into a matched-exposure comparison.

## Integrity and review

Readiness approval bound eight exact source/test/protocol/input files before data access. Guarded preflight accepted the pinned TRAIN SHA256 and runtime. Actual payload read was restricted to the five permitted columns and timestamp index. Signals and seven action schedules were saved before payoffs. Forty-two cells completed in 0.422 seconds, within the 30-minute budget; no five-hour cooling interval was due. Three midnight opportunities were excluded solely for exit boundaries, one per fold.

Runner verification checked 4,436 trial ledger rows across repeated arms/costs (not 4,436 independent trades), with maximum signed-cash discrepancy 1.933e-12 bps against the 1e-7 bps absolute tolerance. Saved schedules reproduced results exactly in memory. Completion and readiness hashes were freshly rechecked by the coordinator. Twenty-five synthetic tests and nine research-access tests passed in this implementation stage. Independent final saved-evidence review is COMPLETE and approved the NO_GO result. One guarded verification reread independently reconstructed all signals, 4,436 trials, 42 fold cells and 14 pooled cells; 84,601 recursive comparisons passed, with maximum absolute numeric difference 6.803e-10, below the frozen 1e-7 tolerance. Source, input and completion hashes matched. See [final review](final_review.md) and [receipt](final_review.json).

## Decision and remaining uncertainty

Close the exact daily low-volume reversal rule. Do not train a larger neural network or another 2M PPO batch on the strength of this negative rule test. Do not flip direction because one control has a small pooled base positive. The existing features/entry contracts have not yet produced an accepted robust tradable edge in the completed studies; this does not prove no profitable BTC model can exist.

Independent result verification is complete and this report is sealed in report_manifest.json. No empirical task remains in this study. Any future empirical study needs a separately justified new hypothesis or changed integrity concern, checked against the completed ledger, with a frozen budget and gates before outcomes. No additional market run is queued by this report. Repeatedly consumed TRAIN cannot provide independent confirmation. VAL/TEST/September outcomes remain untouched by this study, the collector stays stopped, and no live orders are authorized.

Artifacts: [protocol](protocol.md), [readiness](readiness_review.json), [saved result](run/result.json), [completion](run/completion.json), [ledger](progress.md), [prior synthesis](../version4.100_research_synthesis/evidence_matrix.md).
