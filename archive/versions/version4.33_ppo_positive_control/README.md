# v4.33 synthetic PPO positive control — completed

Accepted run: `registered_run`, 2026-10-02. All six cells finished exactly
16,384 transitions each (98,304 total). No historical market datasets loaded.
No existing production model, configuration or live collector source changed.

## Finding

The registered 90% signal-task accuracy screen FAILED. Under this bounded
configuration the simple recurrent policy learned the cue better than the
custom extractor policy in both seeds. Neither reached 90%. The independent
target controls stayed near chance. This identifies a useful learning-speed
question, not a demonstrated cause of the original negative trading returns.

| Arm | Seed | Initial deterministic accuracy | Final accuracy | Mean raw synthetic reward |
|---|---:|---:|---:|---:|
| Custom + signal | 42 | 38.56% | 38.96% | -0.2207 |
| Custom + signal | 43 | 19.71% | 36.38% | -0.2725 |
| Flat + signal | 42 | 32.86% | 61.36% | +0.2272 |
| Flat + signal | 43 | 39.66% | 75.24% | +0.5049 |
| Custom + independent target | 42 | 33.71% | 33.92% | -0.3216 |
| Custom + independent target | 43 | 32.88% | 32.75% | -0.3451 |

Each evaluation has 6,144 generated transitions, unseen during training. Reward
is +1 for matching an observed categorical cue, -1 otherwise. These rewards are
NOT trading PnL. Expected independent-target accuracy is 1/3, reward -1/3.
Initial-to-final comparisons include fitting the normalizer as well as weights;
final normalized observations are identical across arms at the same seed.

## Additional read-only checks

`scratch/v433_learning_review.py` was added after the initial outcomes as an
exploratory attribution check. It does not fit models or change checkpoints.

- A fixed oracle that reads the first three NORMALIZED inputs achieves 100%
  signal accuracy in both seeds. Thus normalization has not removed the cue in
  this test. Its independent-target accuracy remains approximately 33%.
- Direct recurrent distribution calls reproduce the saved deterministic
  predictions. Episode reset flags match every 32-step boundary.
- Paired arms see identical normalized observations, and both signal arms
  see identical target sequences. Train/evaluation seed ranges are disjoint.
- Each saved market-normalizer count is exactly 16,388.0001 (16,384 steps,
  four initial observations, initialization epsilon); evaluation leaves its
  statistics frozen. All policies changed weights and have finite parameters.

Deterministic accuracy can hide a policy that barely prefers the right action:

| Signal arm | Seed | Mean probability assigned to correct action | Mean entropy |
|---|---:|---:|---:|
| Custom | 42 | 33.51% | 1.098488 |
| Custom | 43 | 33.55% | 1.097980 |
| Flat | 42 | 34.30% | 1.097892 |
| Flat | 43 | 34.48% | 1.097945 |

Uniform three-action entropy is 1.098612. Even the better deterministic flat
policies remain close to uniform when sampled at this endpoint. Do not equate
75% deterministic cue accuracy with a confident sampled policy, future market
direction accuracy or any probability of trading profit.

## Scope limits and decision

The cue is immediate, with all actions always available. We did NOT test
CryptoTradingEnv's price accounting, real feature construction, costs, sparse
entry opportunities, delayed exits, or long-horizon credit assignment here.
The production extractor, market-only normalization, separate LSTM128 actor
and critic and core PPO hyperparameters were used. Rollout length128,
batch128, four epochs, four CPU environments and the16k budget differ from
production. Only two seeds were used. This is not proof the production setup
cannot learn given 2M transitions, nor proof that the custom network contains
a coding defect. The two extractors also induce different parameterizations
and initializations; the comparison does not isolate an individual GRN,
Time2Vec, dropout or optimizer mechanism.

The synthetic cue exists independently of order-book data. Therefore waiting
for the live collector is unnecessary for investigating this learning-speed
observation. It does NOT establish that real market data contain a tradable edge.

Follow-up completed in v4.34: a read-only gradient attribution found critic
gradients dominate several synthetic signal minibatches and global clipping is
active there. The separate market-data audit found clipping inactive in seven
of eight samples, so this does not explain the trading outcome. The paired
evidence and its limits are recorded in
`../version4.34_synthetic_gradient_attribution/README.md`. No PPO intervention
or full market retraining was selected from the synthetic test.

## Verification and reproduction

- Full suite: 196 tests passed, including four new probe tests.
- All six saved model/normalizer pairs reloaded; exact 16,384-step endpoints.
- All 36,864 final evaluation transitions reproduced, including saved targets,
  rewards, actions and reset flags; before/after reward arithmetic checked.
- 40 completion artifact hashes plus source/config/runtime fingerprints checked.
- Independent read-only code review found no blocking correctness issues.
- Supplemental normalized-oracle, paired-input, distribution and reset checks passed.
- Collector PID42136 remained running with current_error null, fresh usable
  quotes and its previously recorded single gap at the final status check.

No command is needed to complete this study. Recheck saved artifacts without
retraining:

```powershell
python experiments/ppo_positive_control.py verify --out versions/version4.33_ppo_positive_control/registered_run
python scratch/v433_learning_review.py
```

`run --out ...` trains synthetic models in a NEW directory and is not a resume
command. Never use these synthetic checkpoints for trading. Collector operation
remains separate, including the previously agreed24-hour operational review.
