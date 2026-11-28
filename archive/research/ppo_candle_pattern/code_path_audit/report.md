# Code path and learning-evidence audit — 9 November 2026

## Conclusion

No new broken input connection, omitted optimizer parameter, nonfinite checkpoint or reward-sign defect was established in the inspected current paths. This is not a proof that all project code is defect-free. The strongest observed synthetic failure is that useful conditional direction information does not become the selected action, while WAIT increasingly dominates and sampled rewarding entries disappear. We have narrowed the behavior, not proved the initiating cause or a reliable repair for BTC losses.

The important new results are a saved optimizer audit, a comparison of training action support across the saved early/late rollouts, and an exact limitation of our last gradient intervention. No market data, environment, policy inference or training was run. Six synthetic checkpoint archives were decoded as tensors on CPU, 36 saved rollout summaries were analyzed, and a 24-row pure-tensor logit calculation was checked. Production and running research sources were not edited. This is a primary-agent internal audit, not an independent review.

## 1. New saved-artifact findings

### The rewarding action becomes rarely sampled

The native explicit-cue control gives the following first-decision action counts. Each displayed rollout has 176 episode starts across the eight environments.

| Seed | Correct / wrong / WAIT, rollout 1 | Correct / wrong / WAIT, rollout 64 | Raw advantage at rollout 64, correct / WAIT / wrong |
|---|---|---|---|
|42|60 / 51 / 65|1 / 1 / 174|+0.4668 / −0.0011 / −0.6519|
|43|55 / 66 / 55|1 / 4 / 171|+0.3711 / +0.0009 / −0.2686|
|44|60 / 57 / 59|1 / 1 / 174|+0.4116 / −0.0035 / −0.5164|

Across all 36 retained snapshots (three recipes, three seeds, rollouts 1/8/32/64), mean raw first-decision advantage ranks correct > WAIT > wrong. These are conditional sample means, not causal action values or the final minibatch-normalized gradient. Late correct-action means can have only one observation. This does not establish a confidence interval, full intermediate trajectory, or gradient direction on every minibatch. Earlier instrumentation separately measured a favorable first-decision directional logit gradient in all 24 seed/update averages during updates 1–8.

The later-WAIT intervention retained only 5/3/2 correct first requests at rollout 64 for seeds 42/43/44, despite removing the selected derivatives. The direct-coefficient comparison retained 1/2/2. Thus the failure is not explained by the saved correct actions having a lower mean advantage than WAIT. Low action support is an observed consequence and possible feedback mechanism; these endpoint snapshots do not prove it initiated the collapse.

Sources: [computed snapshots](results.json), retained `explicit_run`, `later_wait_run`, and `direct_run` `rollout{1,8,32,64}.json` files; [earlier measured gradients](../early_updates.md).

### The optimizer includes the intended paths

All six inspected final checkpoints (explicit and later-WAIT, seeds 42/43/44) contain 80 unique parameter tensors after resolving shared-extractor aliases. All 80 have finite saved Adam first/second moments and step counter 1,280. All parameter tensors are finite. The single optimizer group retains learning rate 0.00003, coupled weight decay 0.0001 and minimization mode. Shapes agree between parameter tensors and optimizer state.

Calendar projection norms are 1.2971/1.2464/1.1295 in the controls and 1.2834/1.3459/1.1615 in the interventions. These projections were explicitly initialized to zero. Their nonzero final values rule out a completely frozen calendar branch in those runs. LSTM and action-head parameters have optimizer state too. Nonzero optimizer moments alone do not prove useful learning: weight decay contributes to Adam moments, and optimizer step counters do not certify a meaningful change in every coordinate.

Parameter names were associated with the optimizer by this implementation's registration order after removing shared-storage aliases, with count and shape checks. No policy was instantiated. Checkpoint hashes matched their existing endpoint receipts. [Reproducible audit code](analyze.py) and [results](results.json).

## 2. The previous intervention did not remove the complete WAIT preference direction

[The implemented hook](../later_wait.py) sets only the later-row derivative for logit z0 (WAIT) to zero and preserves z1/z2 (LONG/SHORT). It correctly implements its narrow registered plan. It is not equivalent to eliminating later-row pressure on WAIT relative to trading.

For a differentiable categorical actor/entropy loss, adding a constant to all three logits changes nothing, so its logit gradient satisfies g0+g1+g2=0. Define the contrast M=z0−(z1+z2)/2. Under a hypothetical direct Euclidean gradient step of size η:

- Original ΔM = −η[g0−(g1+g2)/2] = −1.5ηg0.
- With only g0 zeroed, ΔM = η(g1+g2)/2 = −0.5ηg0.

One third of this particular logit-space contrast pressure remains. This is **not** a measured fraction of learned WAIT probability, Adam parameter updates, cumulative loss, or BTC damage. Shared network Jacobians, Adam preconditioning, weight decay and subsequent sampling prevent that extrapolation. The latest report already noted that LONG/SHORT and shared parameters could still affect WAIT; this audit quantifies the simple local reason.

The 24-row tensor check includes PPO-style clipped ratios and entropy, confirms the gradient sum identity, and reproduces the one-third relation with maximum residual 6.94e−18. An algebraic projection onto the LONG-minus-SHORT direction removes the chosen contrast while preserving their difference in logit space. This projection was checked only as arithmetic, not added to a model or selected as a profitable remedy. Therefore the latest negative result closes **the tested one-coordinate intervention**, not every later-state credit-assignment hypothesis.

## 3. Source-path review against earlier evidence

| Path | Current behavior checked | Interpretation |
|---|---|---|
|Observation → history projection|`CalendarIndex` appends a day key. `QuarterExtractor` gathers the bound history, restores input order with the inverse index, and adds trainable calendar/pending projections to the 82-field base extractor.|The table is input data; gradients need not flow into the integer key. The learned projection is connected. Hourly detail is a completed-day view, not a rolling intraday 28-day window. This is the declared recipe, not newly identified leakage.|
|History / base features → recurrent actor|The active extractor receives one base frame; attention is disabled. Calendar detail bypasses the base GRNs but is added before the LSTM. Actor and critic have separate LSTMs and share the feature extractor.|Separate LSTMs do not imply separate feature-extractor gradients. Critic interference is possible but not established by these endpoint moments. Earlier supervised feature readout success does not imply native actor success.|
|Requests → execution → reward|`NextClose` sends the preceding request to the underlying environment and exposes the pending request. `MandateEnv` uses true settlement and zero entry shaping. `FixedRewardNormalize` leaves rewards unnormalized. Root reward is the cost-inclusive log-equity change, subject to its documented floors/clipping.|In the three-transition fixture, only the first request enters before the planted move. The next may enter after it; the last request expires. The verified rule policy profits under both costs. This is a learnable-economic fixture, not evidence of exploitable BTC patterns.|
|Rollout → recurrent training|Installed RecurrentPPO stores pre-action recurrent state with the observation, uses episode-start masks, and trains on padded sequences with valid-row masking. Advantage normalization, actor/value/entropy losses and global gradient clipping are native.|No custom override replacing the native PPO loss was found. `ObservedPPO.train` calls its parent before telemetry. This review does not re-prove every runtime sequence identity.|
|Train vs evaluation mode|Collection switches dropout off; PPO updates switch it on. The GRNs retain dropout 0.2.|Known mismatch, not a newly discovered sufficient cause. Prior dropout-off tests did not provide a consistent repair. No repeated dropout sweep is justified here.|
|Final model → evaluation|The external table is nonpersistent and explicitly rebound on load; weights/scalers and first-action outcomes were checked in the completed study.|No evidence here that an unbound table or wrong reward normalization generated the all-WAIT result.|

Source links: [history policy](../../ppo_quarter_hour_detail/policy.py), [fit and evaluation](../../ppo_quarter_hour_detail/jobs.py), [request delay](../../ppo_quarter_hour_detail/timing.py), [environment and normalizer](../../reward_alignment_execution/adapter.py), [model settings](../../reward_alignment_execution/runner.py), [extractor](../../../custom_networks.py), [environment reward](../../../trading_env.py), [fixture](../fixture.py), [explicit cue](../explicit_cue.py), [verified rule controls](../verified.json).

Installed source reviewed: `sb3_contrib/ppo_recurrent/ppo_recurrent.py` collection/training and `sb3_contrib/common/recurrent/policies.py` feature sharing/recurrent processing. Their identities are recorded in [source identities](sources.json).

## 4. What remains unresolved, in priority order

1. **Why the conditional actor update loses to the common WAIT preference on this known-cue fixture.** This is more specific than saying the network cannot recognize patterns. The remaining discriminator is the direction and magnitude of actor/critic contributions through the shared cue representation and the resulting optimizer displacement, rather than another endpoint accuracy or WAIT-only derivative test. Such an audit would need aligned rollout tensors and parameter gradients; current endpoint moments cannot separate them. Any future backward-only diagnostic should state its frozen anchors and avoid claiming that one local step explains the entire fit.
2. **Whether the real market inputs contain a cost-covering, generalizing conditional target that this recipe misses.** Existing stateful BTC probes did not demonstrate an economically useful extractor advantage. The synthetic failure cannot establish the cause or share of BTC losses. The matched market comparison remains the active market work.
3. **Learning speed, shared-gradient effects and representation scale.** The direct cue coefficient learned the rewarding sign but remained about 0.023–0.026; the old retrospective fixed-network switching thresholds were about 4.57–4.97 at the median. This is a magnitude mismatch at the saved endpoint, not a required learning-rate multiplier or proof that longer training fixes it. Do not extrapolate the final threshold to initialization.

Do not repeat the completed reward-sign, normalization, dropout or stale-recurrent-state studies without a changed question. The [prior network audit](../../custom_network_external_audit_review.md), [reward review](../../reward_objective_review/report.md), [v152 recurrent sensitivity report](../../../versions/version4.152_state_budget_completion/report.md) and [BTC stateful readout](../stateful_run/report.md) keep their scope and negative gates.

## Completed ledger and decision

Completed source tracing, six saved optimizer inspections, 36 rollout-summary reconciliations, pure tensor gradient checks, and this evidence synthesis. Internal checks passed. No new root-cause bug or stable repair is claimed. No independent review was requested or represented as passed. No additional training or market experiment was started. Leave the current BTC/ETH/SOL run unchanged and complete its registered readout. If continuing the synthetic branch, prioritize the narrowly described shared-gradient/optimizer attribution rather than another broad architecture or hyperparameter change.
