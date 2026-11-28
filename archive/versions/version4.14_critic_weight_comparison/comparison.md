# Entry critic weighting comparison

Single-seed 262144-step diagnostic pilot; no profitability claim.

| Arm | Return | Drawdown | Trades | Entry-eligible bars | Blocked non-HOLD actions | Resumed |
|---|---:|---:|---:|---:|---:|---|
| critic_global_seed42 | -23.111% | 23.862% | 369 | 2.22% | 168945 | False |
| critic_balanced_seed42 | -30.072% | 30.320% | 597 | 2.21% | 169644 | False |

Balanced minus global-mean critic return: -6.960 percentage points.

| Arm | Eligible critic MSE | Blocked critic MSE | Eligible explained variance |
|---|---:|---:|---:|
| critic_global_seed42 | 0.1008991152048111 | 0.03457446023821831 | 0.007635951042175293 |
| critic_balanced_seed42 | 0.07251257449388504 | 0.030805684626102448 | 0.12088286876678467 |

Critic metrics use each policy's last pre-update rollout GAE targets, not independent expected returns.
Training losses include repeated optimizer minibatches; compare pre-update rollout fit separately.
Resumed runs restart environment/RNG state and are not equivalent to uninterrupted training.
Do not extrapolate one short pilot to a stable edge. All costs/funding retained; held-out test unused.
