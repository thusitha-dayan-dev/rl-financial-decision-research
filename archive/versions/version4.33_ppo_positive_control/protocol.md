# v4.33 PPO positive control (frozen before training)

Question approved by the user: can the existing PPO/custom extractor learn an
unambiguous artificial signal? This bounded harness isolates learning, not the
CryptoTradingEnv, real feature construction, sparse entries or delayed exits.

Three arms, each seeds 42 and 43, fresh initialization, exactly 16384 steps:
1. custom_signal: production CryptoSotaFeatureExtractor and recurrent policy.
2. flat_signal: identical recurrent policy, default flattened input extractor.
3. custom_null: custom extractor with an independent hidden target.

Observation has 60 market + 17 account fields. Market fields 0..2 are a one-hot
cue of amplitude 2; other quant fields are independent N(0,0.1) nuisance noise;
four final market fields are sine/cosine phase pairs. Account fields are fixed
(first two 1, others 0). Actions 0/1/2 identify the cue. Correct reward +1,
incorrect -1. Null arm preserves observations but uses an independent uniform
target RNG. No target enters observations. IID cues across time; 32-step
terminal episodes. All actions always available, no fees or price accounting.

Use current MarketVecNormalize, market clip 5, reward clip 10, gamma 0.999;
account fields bypass normalization. Match production custom extractor dim128,
time features4, attention off; separate actor/critic LSTM128, one layer,
pi/vf [128,128], optimizer weight decay1e-4. Other PPO hyperparameters read
from pinned config. Bounded-run differences: CPU single thread, 4 DummyVecEnv,
128 steps/env, batch128, 4 epochs, budget16384. No action masking or critic
reweighting. These differences limit conclusions about full training settings.

Training seeds are seed*100 + env index. Frozen evaluation uses 16 envs and
6144 transitions with seed1,000,000 + seed*100 + env index, before and after.
Use deterministic recurrent predictions, correct episode resets, frozen
observation statistics, unnormalized rewards. Evaluate identical streams
across arms. Evaluation never feeds fitting or model selection.

Screen: both custom_signal and flat_signal seeds need >=90% accuracy; both
custom_null seeds need <=45% accuracy on independent targets. Chance expected
accuracy 1/3 and reward -1/3; oracle reward +1. These are operational thresholds,
not significance tests. Keep all arms even if early results disappoint. No
budget/seed/hyperparameter search after results. Failure indicates a bounded
diagnostic failure and motivates isolation; it does not itself prove a bug.

Save models/normalizers, predictions, targets, raw rewards, reset flags, timing,
loss telemetry and source/runtime hashes. Reload and reproduce final evaluation;
verify exact endpoints, finite parameters, normalizer counts unchanged in eval,
normalizer/model pairing and outcome arithmetic. Models are synthetic-only,
stored here, never in production models/ and never deployable trading models.

Keep live collector, production sources and all historical datasets untouched.
Single active run lock. Apply existing five-hour/20-minute active-time cooling
if this small CPU probe unexpectedly reaches that duration. No external orders.
