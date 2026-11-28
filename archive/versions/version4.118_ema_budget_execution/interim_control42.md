# Interim control42 training-budget observation

The first fit completed exactly1,048,576steps with64completed updates/64pairs. At262,144, the runtime scientific-prefix gate passed (policy, optimizer, persisted RMS/settings and reset schedules). This read-only check independently verified the prefix receipt binding, old/new weight-hash metadata agreement, identical logged metrics at262,144 and the262,144/final pair file hashes. It did not rerun the full tensor/optimizer comparison.

| Budget | Last4update mean critic explained variance | Last4update mean policy entropy |
|---|---:|---:|
|262,144|0.2889|1.0867|
|524,288|0.4747|1.0864|
|1,048,576|0.7510|1.0711|

These are training-rollout statistics. Critic explained variance rose descriptively, while mean training-state entropy declined modestly and remains near the three-action maximum1.0986. The latter is not an eligible-entry decision metric. Changing rollouts, policy and normalization statistics mean neither statistic proves generalization, better market forecasts or profitable entries. Final tensors differ from262,144, which demonstrates updates occurred, not their economic quality. No saved evaluation streams exist yet: the fixed protocol evaluates after all six fits to preserve training continuity. The second fit soft42 is running and has also passed its262,144prefix gate. No new evaluation was started and no settings changed.

Decision: continue the already-approved batch. v114 INSUFFICIENT_SUPPORT is unchanged. Compare returns, costs, trade support, drawdown and eligible-state telemetry when the registered evaluations complete. Sources and exact snapshot/window metrics are recorded in interim_control42.json.
