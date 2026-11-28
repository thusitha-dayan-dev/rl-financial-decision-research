# Fixed entropy schedule — conclusion

Six65536step fits and independent verification completed. The unchanged overall
gate FAILS: signal42passes,43/44fail sampled drawdown; all null controls valid.
All signal mean returns positive in both modes. No market promotion or full2Mrun.
Registered status3568.808s; combined3583.208s (~59min43s), below7200active seconds.

| Arm | Seed | Deterministic mean net | Sampled mean net | Deterministic DD% | Sampled DD% | Trades det/sample |
|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | 125.75654 | 55.86535 | 0.06714 | 0.89240 | 57/78 |
| null | 42 | 0.00000 | -6.41933 | 0.00000 | 0.41790 | 0/13 |
| signal | 43 | 116.06027 | 61.91166 | 0.47949 | 1.24549 | 59/79 |
| null | 43 | 0.00000 | -4.62910 | 0.00000 | 0.82808 | 0/17 |
| signal | 44 | 130.28905 | 88.00514 | 0.06714 | 1.30954 | 59/78 |
| null | 44 | 0.00000 | -9.00719 | 0.00000 | 0.83106 | 0/15 |

The fixed schedule retained0.03through32768steps, then decayed linearly to0at65536.
All768coefficient records and6checkpoint definitions reconcile with independent
literal Fraction arithmetic. Every fit used2048Adam steps and1024entry opportunities.
Initial weights and exogenous training paths match both constant controls.

Against constant0(v490), all three signal seeds improve sampled mean net:
55.865vs-1.144,61.912vs41.304,88.005vs81.737. Deterministic42no longer all-HOLD;
43improves,44unchanged. This describes the fixed schedule's total effect within
this experiment, not proof of an exploration mechanism or out-of-sample profit.

Against constant0.03(v487), seed42 deteriorates in both modes;43deterministic
unchanged and sampled slightly improves;44improves both modes. The registered
pass count stays1of3. SampledDD43 remains1.2455%;44decreases from1.6582%to1.3095%
but is still above1%. Reduced average loss or positive mean cannot override risk.

Matched diagnostic sampled mean net43.224/44.956/49.929; NONE entries33/37/34
versus38/38/37atconstant0.03. Mean correct probabilities~.595/.612/.620 improve
modestly. These matched paths differ from original sampled gate paths, so they
are supplementary and cannot attribute individual original worst drawdowns.
Do not reuse v488original loss attribution as exact v491 event attribution.

## Decision and next boundary

Do not promote this schedule, lower the gate or launch full2Mtraining. Preserve
v487 and v491 as frozen research evidence; there is no universally dominant
schedule across seeds/modes and no fully passing candidate. This closes the
registered entropy branch (constant0.03,constant0,one fixed decay schedule).
Do not run another coefficient/schedule sweep on these consumed paths.

Next authorized research should consolidate the positive-control design and
risk/decision objective against the intended deployment behavior before choosing
another intervention. In particular deterministic action selection and sampled
policy robustness are distinct requirements; document their purpose without
retroactively changing this study's gate. Revisit decision-opportunity learning
and economic risk representation if a new bounded hypothesis is justified.
A historical-development market pilot remains contingent on a coherent control
and protocol; synthetic positive returns do not establish BTC profitability.
No subsequent fit, new diagnostic or gate change has been started in this closure.

## Verification and limits

Six pairs/94artifact hashes verified;12baseline replays,12zero matches,12final
reload streams and48same-environment causal replays recorded. Independent audit
reconciles48new ledgers,18references,12v487matched baselines,12v490secondary
final streams, primary/secondary deltas, gates, schedules and checkpoint metadata.
See [receipt](independent_review.json) and [pre-run review](pre_run_review.json).
No independent OHLC-to-execution or policy-forward reconstruction. Telemetry
is reconciled, not regenerated from unsaved training rollouts.

Eight focused tests and33related regressions passed; reviewer independently
ran7nontraining checks. A module/local variable shadow bug was caught/fixed
before launch with failing/passing behavioral regression; no registered fit was
lost. No review omitted. No production edits, protectedtest/September, market
rows, collector restart, Oracle actions or live trading.
