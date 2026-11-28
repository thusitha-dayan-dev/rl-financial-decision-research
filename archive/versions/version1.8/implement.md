# Version 1.8: Fee-Curriculum Learning (The "Preschool" Phase)

## Overview
In version 1.7, the agent's Critic Network achieved a phenomenal **87.5% `explained_variance`**, proving that it had successfully and deeply mapped the market direction. However, during the deterministic evaluation, it still executed exactly 0 trades. 

The mathematical reason was that the optimal directional trades available in the 15-minute timeframe had an expected profit marginally lower than the 0.12% round-trip friction (fees + spread). Due to RL optimization, the agent rationally chose to hold cash to protect capital rather than take mathematically negative expected-value trades.

To overcome this, **Version 1.8** introduces **Fee-Curriculum Learning** (Plan B), creating a "Preschool to Real-world" training environment.

## Architectural Changes & Bug Fixes

### 1. `trading_env.py` - Dynamic Friction injection
- Added `set_friction(self, fee: float, spread: float)` method.
- *Reasoning:* Enables the training loop to dynamically adjust the environment's transaction fee and spread on the fly without causing Inter-Process Communication (IPC) overhead or breaking `SubprocVecEnv` isolation.

### 2. `train_agent.py` - Fee Curriculum Callback
- Implemented and injected `FeeCurriculumCallback`.
- **Phase 1 (0 to 3.2M Steps - 40%): The Preschool Phase**
  - Transaction fees and spreads are forced to `0.00`.
  - *Result:* Any directional edge the agent finds is instantly profitable. The agent rapidly un-learns its fear of trading, crosses the `0.15` action threshold, and forms strong, confident trading habits.
- **Phase 2 (3.2M to 8M Steps): The Real-World Phase**
  - The fees and spreads linearly ramp up to their true max values (`fee=0.0004`, `spread=0.0002`).
  - *Result:* As friction returns, the agent doesn't panic and stop trading. Instead, it learns to **cherry-pick**. It drops the borderline trades that no longer beat the spread, while continuing to execute its highest-conviction trades.

## Expected Outcomes
- We expect the agent to break out of the `0.00` evaluation reward plateau within the first 1-3 Million steps (during the frictionless phase).
- As the fees ramp up after 3.2M steps, the trading frequency (`ep_len_mean` drops/trade count decreases) will naturally decline as the agent becomes highly selective, resulting in a robust, cherry-picked strategy by 8M steps.
- We deliberately chose to train this version from **scratch** (Step 0) rather than resuming the v1.7 model, to avoid "Loss of Plasticity". Starting fresh allows the agent to build the brain-to-action connection organically in a zero-fee environment.
