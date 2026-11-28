# Version 2.1 Implementation Plan & Notes

## Goal
Fix "Reality Gaps" in the trading simulation to improve the real-world performance of the trained PPO agent. 

## Changes Made
1. **Maker vs Taker Fees**:
   - Introduced a `maker_fee` parameter (0.01% default) in `CryptoTradingEnv`.
   - Take Profits (`tp`, `gap_tp`) are now treated as Limit Orders. They incur the `maker_fee` instead of the higher `transaction_fee` (Taker fee).
2. **Limit Order Slippage**:
   - Limit orders (Take Profits) no longer incur slippage in the environment, simulating real-world limit order mechanics where orders are filled at the specified price or better.
   - Market orders (Stop Losses, Liquidations, manual entries/exits) still incur realistic slippage based on ATR.
3. **Action Space & RL Mechanics**:
   - Kept SB3-compatible `Box` Action space to prevent breaking the `custom_networks.py` architecture, but completely overhauled the mapping.
   - Replaced raw direction values with 5 Target Intents: `OPEN_LONG`, `HOLD_LONG`, `CLOSE_ALL`, `HOLD_SHORT`, `OPEN_SHORT`. This solves the "Hold Dead Zone" and "Forced Pyramiding" bugs.
4. **Dynamic Risk Management**:
   - The agent can now dynamically tighten its Stop Loss (trailing stop) and move its Take Profit on every single 15-minute step while holding a trade.

## Rationale
In previous versions, Take Profits incurred taker fees and negative slippage, which artificially depressed the reward for winning trades and penalized holding. By treating TPs as proper limit orders, the environment accurately reflects the advantages of limit orders, allowing the RL agent to discover more profitable and realistic trading strategies.
