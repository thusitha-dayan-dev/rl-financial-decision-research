# Critic weighting comparison: completed review

## Decision

Do not promote balanced critic weighting to production or extend it automatically
to 2M steps. It did not improve real-cost validation in this single-seed short
comparison. Neither arm is profitable. This is evidence against the proposed
change here, not a universal conclusion about every seed or budget.

## Integrity

Both fresh runs reached exactly 262144 transitions, 16 completed rollouts and
160 optimizer epochs without recovery. Saved model/normalizer pairs, result and
summary hashes, source/data/runtime pins, telemetry endpoints and finite
parameters/losses passed checks. Loaded weighting modes match their arms. No
training process remained active when inspected. The shared active clock recorded
4024.62 seconds (about 67 minutes), below the five-hour cooling threshold.

The global-mean baseline exactly reproduces every policy state tensor and final
validation metric of the v4.13 unmasked seed-42 baseline. ZIP hashes differ because
experiment metadata differs. This supports baseline implementation equivalence
for this run, not a claim that every code path is bug-free.

Held-out test performance was not evaluated. No production source/settings or
model weights were changed in this review. See completion_verification.json.

## Fixed-endpoint validation

| Metric | Global mean baseline | Balanced critic |
|---|---:|---:|
| Net return | -23.1111% | -30.0716% |
| Maximum drawdown | 23.8618% | 30.3203% |
| Trades | 369 | 597 |
| Profit factor | 0.5607 | 0.6222 |
| Win rate | 27.9133% | 30.1508% |
| Average net P&L/trade | -$6.2632 | -$5.0371 |
| Fees paid | $566.34 | $893.07 |
| Reported slippage component | $1004.54 | $1582.81 |
| Funding paid (negative means received) | $10.58 | -$28.08 |
| Long exposure | 11.78% | 9.51% |
| Short exposure | 8.77% | 22.81% |

Balanced return is 6.9605 percentage points worse, with 228 more trades and 6.4585
percentage points more drawdown. Slight improvements in win rate, profit factor
and mean trade loss did not improve the portfolio. These different trajectories
do not isolate a causal cost-only effect. Do not subtract slippage again from
net P&L, which already uses execution prices. No new cost-free replay was run.

## Critic fit is mixed

The last pre-update rollout shows eligible MSE .100899 -> .072513 and explained
variance .007636 -> .120883. Broader telemetry gives a less consistent picture:

| Eligible-state fit | Global mean baseline | Balanced critic |
|---|---:|---:|
| All 16 rollouts: count-weighted MSE | .125625 | .121500 |
| All 16 rollouts: median explained variance | .041553 | .023163 |
| Last four rollouts: count-weighted MSE | .092016 | .082542 |
| Last four rollouts: median explained variance | .111495 | .060695 |

Policies generate different states, rewards, normalization statistics and GAE
targets, so lower MSE alone does not prove better conditional value prediction.
Last-four summaries are descriptive, not a new checkpoint-selection rule.
The logged train/value_loss uses different objectives between arms and is not
the same error measure. No best intermediate checkpoint was selected.

Training eligibility barely changed: 5809 versus 5799 of 262144 transitions,
about 2.2%. Final global entropy losses were -1.0984 and -1.0979. Greater critic
weight for entries did not establish selective, profitable decisions.

## Next direction

Entropy adjustment, entry masking and critic weighting have not produced a
demonstrated profitable improvement. Do not stack them into another long run or
describe them as confirmed profit-restoring bug fixes.

Before further expensive PPO tuning, reassess whether the current observations
support a repeatable predictive/economic edge under the entry/exit and cost
assumptions. Prior linear signal/cost-visibility and order-book probes already
exist; inspect their limitations before designing a new chronological signal
test, rather than rerunning them unchanged. Freeze the question, baseline and
success criteria before inspecting new results. Repeatedly used validation is
not an unbiased final performance estimate; retain the untouched test for a
frozen design.

No next long training was launched. This review establishes the result and its
limits; a broader strategy/signal redesign has not been implemented.
