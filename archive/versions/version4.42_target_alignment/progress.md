# Execution ledger — v4.41 target/execution alignment plan

Scope: new experiment/tests/version only; preserve pinned project and collector.
User authorized implementation and running the whole comparison.
Pre-flight: target helper, common-purge helper and runner share index semantics.
Ruling: reject discontinuous input rather than drop scoring rows, preserving
the approved exact outer population and payoff comparison.
Ruling: new files in the existing shared workspace isolate the implementation;
do not move/reset the live checkout or omit its uncommitted pinned dependencies.
No commit, merge, deployment or change to production is part of this task.
Tasks: (1) timing tests/helpers, (2) paired fitting and verification runner,
(3) review and216-fit run, (4) reload verification, report and collector check.

Task1 complete: eight tests initially failed with absent module, then passed.
Task2 complete: runner reuses original fixed models/selection/payoffs, fits both
target recipes with common delayed purge, verifies216 reloaded models and ledgers.
Preflight: parent source/data/runtime pins valid, TRAIN timeline contiguous;
outer common purge removes one old row in h4/fold1 and zero in other outer folds.
Full suite233 tests passed in10.13s. Independent read-only review in progress.

Independent review complete: no blocking correctness findings; eight tests passed.
Two reporting notes resolved before fitting: clarify mean-prediction wording;
emit an explicit both-costs pass field in comparison.json (no selection change).

Task3 in progress:216 fits launched once into registered_run, log run.log.
At112 fits, common indices and frozen payoff comparisons continue to pass.
No settings changed after observing partial results. Preliminary positive1h
aligned Ridge fold2 has only3 trades, below the20-trade criterion; do not promote.

Task3 complete:216 fits completed, no failures or recipe changes after launch.
Task4 complete: all216 models reloaded;144 outer payoff comparisons and288
scalar ledgers matched. Separate review verified553 artifact hashes and screens.
Elapsed454.56s. Both target recipes fail every both-cost model/horizon screen.
Aligned real cases:13 HOLD,5 traded,2 positive with only3/7 trades. Stop this
branch per protocol. Collector running, pinned recipe unchanged, no current error.
Final report README.md and result_review.json saved; no user action required.
