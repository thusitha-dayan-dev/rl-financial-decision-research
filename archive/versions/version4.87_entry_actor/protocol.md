# Registered non-entry actor-surrogate comparison

User approved comparison following v4.86. Only change: omit non-entry rows from
the actor clipped-surrogate SUM while retaining the original all-valid-row
denominator. Advantage normalization uses ALL valid minibatch rows as before.
Entropy loss, value loss, clipping, target-KL calculation/stopping, schedules,
optimizer, three unmasked actions, observations/reward/environment are unchanged.
Entropy remains0.03. Eligibility is recorded from the environment's pre-action
entry_eligible telemetry, independent of chosen action or hidden class. HOLD and
NONE opportunities are included. Recurrent padding rows are always excluded.
No entry-frequency reweighting or action masking is added.

Six fresh65536step cells: signal/null x seeds42/43/44. Use v4.83 original baseline,
not v4.85entropy0. Baseline12final streams must replay exactly before fitting;
all12initial streams and weight digests must match. Paired exogenous training
paths must match the parent. Same1024entry opportunities/fit; same4env,128steps,
128minibatch,4epochs and fixed learning recipe. Record per-update valid/eligible
row counts, processed minibatches, actor loss support and Adam steps. KL-dependent
update counts may differ as an intervention outcome. No other hyperparameter
changes or checkpoint selection. Baseline is reused verified evidence.

Implementation is isolated subclass/rollout buffer; production training untouched.
Installed train behavior is copied with explicit reviewable differences: entry
surrogate and supporting telemetry only. All-eligible subclass must reproduce
installed training weights/optimizer exactly on a fixed test buffer. Partial
eligibility gradient must agree with manual masked surrogate, and absent/misaligned
metadata must fail. Test recurrent cyclic batches/padding and empty-entry batches.

Original v4.83 gate unchanged: all three signal seeds positive net both modes,
>=50%deterministic and25%sampled rule capture, at least32trades each, drawdown<=1%,
all null means<=0. Gate uses original two path families. Additionally12matched
probability diagnostic streams use v4.84roots/definitions; never replace gate
sets or select favorable results. Compare errors, probabilities/entropy, costs,
trade counts/DD and baseline deltas for all seeds/arms.

Six final model/normalizer pairs,12reload reproductions,12baseline replay streams,
12zero matches,12new final and12matched streams;48saved ledgers causally replayed
using unchanged fixture. Installed parent class may load saved treatment policy
for inference only; treatment continuation requires the explicit subclass.
Verify checkpoint treatment flag, recipe, endpoint, eligibility telemetry and
source/parent/artifact pins. Independent pre-run and saved-numeric review required.
Same-implementation replay is not independent OHLC-to-execution reconstruction.

7200active-second cap includes baseline/training/evaluation/replay/independent
numeric review; no extension. Existing5h/20mincooling not reached. No duplicate
run, overwrite, automatic incomplete-run resume or2Mbatch. No market inputs,
protected test/September access, collector restart, production change or live
orders. If treatment fails retain evidence and do not add interventions mid-run.
Passing is synthetic learning evidence only; profitability remains unproven.
