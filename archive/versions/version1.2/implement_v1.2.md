# 🛠️ Implementation Plan v1.2: Fixing 'Sell' Spamming & Short Bias

Based on the evaluation metrics, the AI is heavily skewed towards "Sell" actions (17,917 Sells vs 620 Buys) and is spamming the action space. I have analyzed the math and behavior, and discovered *why* it is doing this.

## 🔍 The Root Causes

1. **The PPO Action Space Squeeze (Why it spams):**
   - PPO uses a continuous Gaussian distribution for its actions. If the AI is holding a profitable Short trade and wants to keep holding it, it should technically output a value between `-0.4` and `-0.1` (our "Hold" zone).
   - However, because neural networks have random noise (Standard Deviation), if it outputs `-0.2`, there is a high risk it accidentally samples `> -0.1` and accidentally **closes** the trade! Closing a highly profitable trade accidentally is a massive mathematical disaster for the AI.
   - To completely avoid this risk, the AI pushes its output safely to the extreme: `-1.0`. It knows this will trigger a "Sell" (Open Short) command. It also knows our strict guardrail will reject the new trade and issue a small penalty (`-0.05`).
   - The AI has mathematically decided that **eating a small -0.05 penalty every step is better than risking an accidental trade closure**. Thus, it "spams" Sell just to stay in the trade!

2. **The Yield Farming Exploit (Why it only Shorts):**
   - Crypto funding rates are generally positive (Longs pay Shorts). The AI realized that holding a Short position pays it a continuous, risk-free interest rate (Funding Rate). 
   - Instead of learning Technical Analysis and Price Action, it learned to "Yield Farm". It opens Shorts and holds them forever to collect interest.

---

## 🛠️ Execution Strategy (Proposed Fixes)

### 1. Fix the "Hold" Intent Translation
Instead of forcing the AI to thread a needle to Hold a trade, we will adapt to its natural behavior:
- If the AI is already Short, and it outputs a strong "Sell" signal (`< -0.4`), the environment will recognize this as **"Maintain Short Stance"**.
- If the Pyramiding/DCA guardrail blocks a new trade, we will **remove the `-0.05` penalty** and silently translate the action into a **"Hold"**.
- This stops the "Spamming" logs and allows the AI to naturally output `-1.0` or `1.0` to maintain its strong directional biases without getting penalized.

### 2. Force Technical Analysis (Neutralize Funding Exploit)
- In `trading_env.py`, I will set `funding_rate = 0.0`.
- By removing the passive income from funding, the AI can **no longer yield farm**. It will be forced to rely purely on the Technical Analysis indicators (MACD, RSI, Moving Averages) to predict price movements and generate profits.

### 3. Symmetrical Action Thresholds
- I will slightly adjust the thresholds to give the AI a clearer distinction:
  - `> 0.3` = Buy / Maintain Long
  - `< -0.3` = Sell / Maintain Short
  - `-0.15 to 0.15` = Close All Positions
