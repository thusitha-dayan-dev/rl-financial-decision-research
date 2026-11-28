# Version 4.1 — Ongoing Development Plan
**Created:** 2026-09-18
**Status:** IN PROGRESS

---

## Background (v4.0 Smoke Test Result)

v4.0 Thin MDP Smoke Test (2M steps) completed successfully:
- **Architecture:** Working (RecurrentPPO + GRN + Time2Vec)
- **Reward:** Working (pure log-equity, no hacking)
- **Hold Gate:** Working (dual gate, 48-step enforcement)
- **Problem Found:** Entropy Collapse → 99.9% Flat (7 trades only)
- **Root Cause:** Features lack sufficient predictive signal to overcome 0.12% round-trip friction
- **Evidence:** Zero-friction return = -0.49% (near breakeven but not positive)

### Key Learning from 24 Version History (All_VERSION_24_DOUT.md)
- Inactivity Penalty → Failed 4 times (v1.4, v2.0, v2.6, v3.0)
- Reward Shaping Bonuses → Exploited 5 times (v1.4, v1.6, v2.8, v2.9, v3.0)
- Entropy tuning alone → Oscillated 6 times between churning and paralysis
- **Conclusion:** Don't touch reward or penalties. Fix the DATA.

---

## v4.1 Development Phases

### Phase 1: Data Audit & Feature Analysis ⬅️ CURRENT
- [ ] List all current features (market + account) with counts
- [ ] Run Feature Importance Analysis on v4.0 trained model
- [ ] Identify noisy / redundant / collinear features
- [ ] Identify missing features that could add predictive power
- [ ] Document findings in `versions/version4.1/data_audit_report.md`

### Phase 2: Feature Engineering
- [ ] Remove identified noise features
- [ ] Add high-value predictive features (candidates below)
- [ ] Re-run data pipeline with new features
- [ ] Verify new dataset shape and quality
- [ ] Document changes in `versions/version4.1/feature_changes.md`

#### Candidate Features to Add (Research Required):
| Feature | Why | Priority |
|---------|-----|----------|
| Volume Imbalance (Buy vs Sell) | Direct order flow signal | HIGH |
| Funding Rate History | Market sentiment indicator | HIGH |
| Open Interest Changes | New money entering/leaving | HIGH |
| Liquidation Heatmap / Levels | Price magnets | MEDIUM |
| Cross-asset (DXY, ETH/BTC ratio) | Macro context | MEDIUM |
| Orderbook Depth Imbalance | Supply/demand pressure | MEDIUM |
| On-chain (Exchange inflows/outflows) | Smart money tracking | LOW |

### Phase 3: Fix Known Bugs
- [ ] Fix `trading_evaluator.py` → `max_positions=3` to use config value
- [ ] Fix `trading_evaluator.py` → `min_holding_steps` to use config value
- [ ] Connect all files to `config.py` (global variables)
- [ ] Re-evaluate v4.0 checkpoints with corrected evaluator
- [ ] Document corrected eval results

### Phase 4: Re-train v4.1
- [ ] Clean dataset + same pure reward (log-equity)
- [ ] Resume from v4.0 1.75M checkpoint (best checkpoint)
- [ ] ent_coef = 0.03 (moderate — not too high, not too low)
- [ ] Target: 6.4M total steps
- [ ] Monitor entropy — if drops below 0.2, investigate

### Phase 5: Evaluation & Decision
- [ ] Compare v4.1 results vs v4.0 results
- [ ] Compare zero-friction return (must be POSITIVE to confirm feature edge)
- [ ] If positive → scale up training
- [ ] If negative → features still insufficient, consider timeframe change

---

## Decision Log

| Date | Decision | Reason |
|------|---------|--------|
| 2026-09-18 | v4.0 smoke test completed | 2M steps, entropy collapsed |
| 2026-09-18 | DO NOT add inactivity penalty | Failed 4 times in history |
| 2026-09-18 | DO NOT add reward shaping | Exploited 5 times in history |
| 2026-09-18 | Focus on DATA improvement | Root cause = features lack edge |

---

## Files Reference

| File | Purpose |
|------|---------|
| `All_VERSION_24_DOUT.md` | Complete 24-version history analysis |
| `TRAINING_AUDIT_REPORT.md` | v1.0-v3.0 forensic audit |
| `config.py` | Global variables (not yet connected) |
| `versions/version4.0/changelog.md` | v4.0 changes documentation |
| `models/version4.0/` | All v4.0 models, checkpoints, eval results |

---

*Last Updated: 2026-09-18 20:56*
