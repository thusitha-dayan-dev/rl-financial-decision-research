# Implementation ledger — v4.49 comparison_design.md

User authorized implementation, verification and the bounded comparison.
Ruling: continue in the established user workspace with isolated new experiment,
test and version files; preserve existing uncommitted work and all pinned files.
No checkout/reset or copying of large historical artifacts is needed.

Tasks: implement net gate and funding labels; implement paired runner/replay;
run focused/full tests; independent review; execute once; replay/report.
Preflight: all arms share saved G forecasts and chronological membership;
only funding labels differ. Inner decisions must precede all outer outcomes.

Implementation and verification complete before market run: 7 focused tests,
268 full-suite tests passed. Synthetic full runner validates 54 funding models,
all-decision persistence before outer loading, future-prefix invariance and
tamper rejection. Initial red phase: missing implementation; direct cash-slice
helper also tested before implementation. Synthetic fixture timestamp unit
corrected from pandas default microseconds to the required nanoseconds.
Recursive source/data/runtime pins and direct real-data funding label checks
passed with zero market fits. Collector status confirms stopped.
Independent reviewer funding_target_review found no blockers; reporting now
defines signed funding costs and two-action net MSE. Existing NumPy/joblib
deprecation warnings persist; no failed tests.

Completed single registered market run: 54 fits, fit+initial replay 25.38s.
Final post-completion replay passed: 300 hashes, 27 exact parent predictions,
54 funding models, 108 independent ledgers, 81 coefficient checks, 458771
direct cash-slice label checks. Report replay exact. Post-run independent
review reconciled pooled totals and cost ledgers. All three screens fail;
funding MSE worse than zero and train mean at every horizon. Specific hypothesis
closed. No follow-on fits launched and no collector restart.
