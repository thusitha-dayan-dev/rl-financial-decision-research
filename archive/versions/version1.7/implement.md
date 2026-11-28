# Version 1.7: Zero-Trade Paralysis Fix (The "Wall of Fear" Demolition)

## Overview
In version 1.6, the agent successfully learned the market structure (reaching `explained_variance` of 34% and stable `approx_kl` of 0.001-0.004). However, it suffered from a "Zero-Trade Local Optimum" during deterministic evaluation (`mean_reward = 0.00 +/- 0.00`). The agent refused to trade because the immediate friction (fees and slippage) combined with arbitrarily high and double-counted penalties created a mathematical "Wall of Fear" that exploration could not overcome.

Version 1.7 addresses this paralysis through precise architectural surgery in both the environment and the training loop.

## Architectural Changes & Bug Fixes

### 1. `trading_env.py` - Dismantling the Wall of Fear
- **Action Space Threshold Adjusted:**
  - The threshold for the policy mean to trigger a deterministic Buy/Sell trade was reduced from `0.3` / `-0.3` to `0.15` / `-0.15`.
  - The "Manual Close All" deadzone was reduced from `[-0.15, 0.15]` to `[-0.05, 0.05]`.
  - *Result:* The gradient distance the policy mean ($\mu$) must travel to escape the "Hold" state is halved, making deterministic trading mathematically feasible without inducing hyper-churn.
- **Drawdown Penalty Removed:**
  - Removed `reward -= np.log1p(draw * 50) * 0.3`.
  - *Reasoning:* The `symlog_return` already computes step-by-step equity drops (including the instant drop from fees). The drawdown penalty was double-counting this cost, mathematically punishing exploration twice.
- **Consecutive Losses Penalty Removed:**
  - Removed `reward -= 0.1 * self.consecutive_losses`.
  - *Reasoning:* Penalizing the "streak" of losses explicitly caused loss-aversion paralysis (the agent was afraid of closing losing trades and terrified of opening new ones since a 100% win rate is impossible). Pure `symlog_return` correctly punishes the dollar loss without creating paralysis.
- **Chop Penalty Removed:**
  - Removed the arbitrary `-0.2` scalar penalty for trading when ADX < 20.
  - *Reasoning:* The agent must learn that chop is unprofitable organically via fees and stop-outs. A massive static penalty dwarfed the real PnL signal and reinforced the Wall of Fear.

### 2. `train_agent.py` - Entropy Boost
- **Entropy Coefficient (`ent_coef`) Increased:**
  - Boosted from `0.001` to `0.005`.
  - *Result:* Slightly widens the standard deviation ($\sigma$) of the agent's action distribution during early training. This forces the agent to sample deeper into the trading zones (`> 0.15`), giving it the necessary experience to discover the delayed rewards of its internal 34% explained variance without collapsing into pure noise.

## Expected Outcomes
- The agent will no longer be trapped at exactly `0.00` during `EvalCallback`.
- The `approx_kl` may initially show a slight increase due to the higher entropy coefficient but should stabilize rapidly.
- We expect to see meaningful positive (or actively managed negative) `mean_reward` during evaluation as the agent gains the mathematical confidence to execute the strategies it learned in v1.6.
