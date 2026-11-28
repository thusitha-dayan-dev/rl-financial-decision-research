# Registered bridge entropy comparison

Question: does removing the fixed entropy bonus improve the known-cue learning
control under unchanged production-shaped execution? Treatment ent_coef=0.0;
control ent_coef=0.03 is the completed, pinned v4.83 study, with v4.84 frozen
matched-path decision diagnostics. Reuse this verified baseline instead of
retraining it. This is a paired computational experiment, not market evidence.

Six fresh treatment cells, signal/null x seeds42/43/44, exactly65,536steps each.
Same flat128LSTM architecture, optimizer recipe, four environments,512transition
rollouts, minibatch128, four epochs, initial weight digests and exogenous training
paths as v4.83. Every learning recipe key except ent_coef must equal the baseline.
Same1,024useful opportunities per fit, cooldown48, next-open adapter, fees,
funding, reward, observations, action space and artificial cue/clock. Do not
change episode count, useful sample count, layers, temperatures or thresholds.
Target-KL early stopping remains unchanged; resulting optimizer-step counts are
outcomes and need not match. This tests the total effect of the entropy change,
not an isolated gradient component. Initial RMS is unchanged in both recipes.

Before fitting, verify both prior studies' source/artifact chains and receipts.
Reload all six original final model/normalizer pairs and reproduce all12original
evaluation streams exactly. Reuse the18verified rule/HOLD/null references with
their original gate; do not select new seeds. Reconstruct treatment initial
weights and require parent digest; reproduce all12zero arrays and summaries
exactly before each fit. Training path digests must match the corresponding
parent cell and the paired arm. Existing output is never overwritten/resumed.

Final gate is exactly v4.83 on the original deterministic/sampled path sets:
each signal seed positive mean net both modes, >=50%deterministic and>=25%sampled
rule capture, at least32trades each, max episode drawdown<=1%; all three signal
seeds and all nonpositive null means required. Do not substitute the matched
diagnostic sets for gate evaluation. No checkpoint selection; fixed endpoint.

Save six new model/normalizer pairs and reproduce12final streams after reload.
Additionally evaluate the12final v4.84-style matched-path probability streams
(both modes use original deterministic roots); retain raw probability/cue/action
and economic ledgers, unchanged RMS and policy-state checks. Compare to all
six frozen v4.84 baselines: class probabilities, entropy, missed directional
cues, wrong directions and NONE entries, plus net/gross/fees/funding/trades/DD.
Identical exogenous paths do not imply identical account/recurrent histories.

48new saved streams:12baseline replay,12treatment zero,12treatment final,
12matched decision diagnostics. Reconcile their summaries and causally replay
all actions in fresh generated environments; this is same-implementation replay.
Independent numeric audit separately reconciles saved ledgers, comparisons,
gate, paired initial/path digests and checkpoint endpoints. No independent
OHLC-to-execution reconstruction is claimed. Pin sources/tests/protocol/runtime
and parent evidence before evaluation and verify again after completion.

Two active-hour cap includes baseline checks, training, evaluation, replay and
independent numeric review. No automatic extension. Existing5h/20mincooling policy
is retained but cannot trigger within this cap. On failure preserve incomplete
artifacts and stop; do not auto-resume a partially consumed rollout. No2Mrun,
production changes, protected test/September access, market fitting or collector.

Interpretation: passing supports this synthetic recipe and the next separately
specified bridge stage, not BTC profitability. Improved probabilities without
robust gate success mean entropy alone is insufficient. If treatment remains
diffuse, investigate decision-specific learning updates/useful opportunity
sparsity next, without assuming either is the identified cause. Report all seeds,
including null effects and regressions; no additional fit selected mid-study.
