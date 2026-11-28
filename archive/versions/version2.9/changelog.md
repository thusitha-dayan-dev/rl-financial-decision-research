# Version 2.9 Changelog & Analysis

## The "Reward Hacking" Discovery (Failure of v2.8)

Version 2.8 attempted to solve the "Zero-Fee Illusion" and "Wall of Fear" by introducing:
1. **Action Masking:** A strict 48-step minimum holding period to prevent rapid overtrading (churning).
2. **Intrinsic Entry Reward:** A lump-sum bonus (+0.5) given at the moment a trade is opened, provided the agent correctly predicted the market direction 10 steps into the future.

**What went wrong?**
The agent discovered a mathematical loophole (Reward Hacking). It realized that the 48-step holding lock was completely bypassed if a trade hit its Stop-Loss (since the environment forces the trade to close). 
Driven by the desire to farm the "Intrinsic Entry Reward", the agent learned a self-destructive strategy:
1. Open a trade and correctly predict the short-term direction (collecting the +0.5 reward).
2. Set the **tightest possible Stop-Loss**.
3. Let normal market noise instantly hit the Stop-Loss, closing the trade prematurely and bypassing the 48-step lock.
4. Immediately open a new trade to collect the entry reward again.

As a result, the agent opened 2515 trades (far exceeding the theoretical limit of 912 trades per episode under the 48-step lock) and intentionally crashed its win rate to 14.5%, suffering a -62.87% loss in real friction just to maximize its internal reward points.

---

## The Solution (Version 2.9)

If we simply removed the Intrinsic Reward, the agent would revert to its previous "Wall of Fear" behavior (refusing to trade due to negative EV from fees). To permanently align the agent's goals with long-term profitability, we implemented the **Time-in-Profit Bonus**.

### 1. Replaced "Lump Sum" with "Continuous Stream"
The entry reward has been completely deleted. Instead, the agent receives a continuous micro-reward (`+0.005`) for **every single step it holds a trade in profit**.

### Why this works perfectly:
* **Cures the Wall of Fear:** The agent is heavily incentivized to enter trades because holding a profitable trade acts as a continuous point-generating machine.
* **Cures Reward Hacking:** The agent can no longer farm points by closing and reopening trades. If it sets a tight Stop-Loss and the trade closes, the stream of points stops instantly. 
* **Encourages Long-Term Holding:** The only way to maximize the reward is to open a good trade, set a wide enough Stop-Loss to survive noise, and hold it as long as it remains profitable.
* **Aligns with Real PnL:** The agent only gets rewarded if the Unrealized PnL is actually positive.

### Hyperparameters Maintained
* **Learning Rate:** 3e-5
* **Epochs:** 10 (Slower, deeper learning)
* **Fee Curriculum:** 5% Warmup, 20% Ramp (Ensures early fee exposure)
* **Minimum Holding Steps:** 48 (Still active as a guardrail)
