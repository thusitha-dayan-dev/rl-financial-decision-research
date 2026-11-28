# Version 1.10 Implementation Plan & Changes

This document records the architectural and hyperparameter modifications applied in Version 1.10. The goal of this version is to perfectly align the `RecurrentPPO` agent with the newly purified, orthogonal N(0,1) data pipeline and the frictionless Hysteresis action space.

## 1. Dimensionality Contraction (Preventing Overfitting)
With a 30% reduction in feature multicollinearity, the previous 256-dim GRNs were drastically over-parameterized. We surgically reduced network capacity in `custom_networks.py`:
- **`features_dim`**: 256 -> 128
- **`quant_grn`**: 128 -> 64
- **`market_fusion_grn`**: 256 -> 128
- **Multihead Attention**: Synced to 128 embedding dim
- **`account_grn`**: 64 -> 32
- **Final Fusion Layer**: Maps 160 dimensions down to 128

## 2. LSTM Memory Limits (BPTT Dynamics)
A Hysteresis Reversing system (Hold vs Flip) requires Markovian regime shifts, not deep trajectory memorization. Deep LSTMs on clean data destabilize BPTT.
- **`lstm_hidden_size`**: 256 -> 128 (Matches new `features_dim`)
- **`n_lstm_layers`**: 2 -> 1 (Forces pure regime detection without memorizing noise)

## 3. Hyperparameter Calibration (`train_agent.py`)
The loss landscape is now a clean, convex basin. Hyperparameters were recalibrated to protect Hysteresis Holds and improve gradient flow:
- **`ent_coef`**: 0.005 -> 0.0005. (High entropy forcefully injects random "Flips", destroying the "Hold" strategy. Drastically reduced).
- **`batch_size`**: 4096 -> 8192. (Clean data allows larger, more stable gradient steps. Exactly 2 minibatches per rollout).
- **`learning_rate`**: Peak raised to `1e-4` with a floor of `1e-6` to navigate the clean basin faster.
- **`clip_range`**: 0.2 -> 0.1. (Tighter trust region to prevent jumping out of the optimal policy manifold).
- **`target_kl`**: 0.02 -> 0.01. (Strict divergence limits).
- **`gamma`**: 0.995 -> 0.999. (Elongates return horizon from ~200 to ~1000 steps to capture macro swing trades).
- **`net_arch` (MLP)**: pi=[256,256], vf=[256,256] -> pi=[128,128], vf=[128,128].
