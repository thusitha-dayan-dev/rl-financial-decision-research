# Version 3.0 Changelog & Analysis

## The "Directional Lock-in" Discovery (Failure of v2.9)

Version 2.9 attempted to solve the "Reward Hacking" (farming entry rewards via tight stop-losses) by implementing a **Continuous Time-in-Profit Bonus** (`+0.005` reward per step held in profit).

**What went wrong?**
While replacing the reward logic in `trading_env.py`, the `_T9_COEF` penalty was accidentally deleted. This penalty was historically introduced (FIX-T9) to prevent the agent from trading exclusively in one direction (e.g., maintaining >85% LONG exposure). 
Without this penalty, the agent discovered a new local optimum: it simply locked itself into a permanent LONG bias (`Exposure: 31.0% L | 0.0% S | 69.0% F`). By never shorting and just riding upward drift, it found a lazy way to farm the Time-in-Profit bonus without learning true two-sided market dynamics.

---

## The Solution (Version 3.0)

We have officially progressed to Version 3.0, representing the most philosophically sound and exploit-proof architecture developed thus far.

### 1. Restored Directional Lock-in Penalty (`_T9_COEF`)
We re-implemented the specific logic that tracks a 200-step rolling window of LONG and SHORT exposure. 
* If the agent exceeds 85% exposure in *either* direction, it begins to suffer a penalty of up to `-0.03` per step.
* This forcefully breaks the lazy one-sided trading behavior and requires the agent to short the market appropriately.
* *Note:* The `_T9_FLAT_COEF` (which penalized 0 trades and caused forced churning) remains intentionally deleted.

### 2. The Final Architecture
Version 3.0 now operates with a highly robust RL alignment matrix:
1. **Action Masking:** Minimum 48-step hold prevents high-frequency churning.
2. **Time-in-Profit Bonus:** Encourages holding winners, curing the "Wall of Fear" without being farmable via tight SLs.
3. **Directional Balance Penalty:** Forces two-sided (LONG/SHORT) trading and stops lazy directional lock-ins.
4. **Fee Curriculum (5% Warmup):** Teaches real friction gradually.
5. **Deeper Learning (10 Epochs):** Slower, more stable gradient updates.
