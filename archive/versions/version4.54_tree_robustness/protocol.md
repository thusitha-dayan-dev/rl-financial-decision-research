# Descriptive robustness audit of frozen v4.53 Tree decisions

Authorized scope: investigate concentration, calendar/regime dependence,
price/funding attribution, cost sensitivity and losing sequences without fits.
Keep all four Tree arms at all three horizons, including zero-trade and
negative controls. Use SELECTED decisions unchanged, not a new threshold rule.
No model fitting, rule selection, collection or protected data access.

Reconstruct each selected trade from saved outer predictions/actions and the
historical TRAIN environment. Verify decision/entry/exit indices, both saved
cost ledgers, scalar independent cash accounting and parent result totals.
No need to load or refit models: v4.53 already verified their predictions.

Before reading individual trade outcomes, fix descriptive measures:
- Total/mean/median net, win rate, profit factor, counts and LONG/SHORT totals.
- Remove largest1/5 POSITIVE net trades, reporting actual removed counts and
  remaining totals. If fewer winners exist remove only those winners. Removal
  is hindsight sensitivity, not an executable strategy or a new performance.
- Top1/5 share of positive PnL; report separately from share of net total.
- All calendar months from first outer start through final end, including
  no-trade months. Group by decision UTC month. Leave each month/fold out;
  report remaining trades so zero-trade zero-PnL is not called resilient.
- Decision-time24h trailing simple return defines up/down/flat regimes;
  trailing24h log-return standard deviation defines high/low volatility using
  the median of valid rows96:outer_start ONLY, separately for each fold.
  Include every fixed regime bin even when empty. No post-result cut changes.
- Chronological selected-trade longest consecutive negative net sequence;
  zero net breaks a losing streak, HOLD does not. Closed-trade cumulative
  constant-notional net peak-to-trough drawdown includes initial zero. Neither
  is marked-to-market account drawdown, margin risk or an intratrade simulation.
- Gross price, fees, crossing and signed funding cash totals. Same-time
  always-LONG/always-SHORT controls use exact selected entry/exit schedules.
  These isolate direction from timing descriptively; they are NOT independent
  timing placebos or evidence of statistical significance.
- Retain1/5bps crossing outcomes. Algebraic pooled break-even crossing from
  those two linear-cost ledgers is descriptive only; no new actions/fills.

No bootstrap significance claim, optimizer search, new market fits, new regime
strategy or gated confirmation. Reused TRAIN and post-result choice to audit
positive Tree observations limit inference. Report every horizon/arm/cost.
Original all-fold screen remains failed. This audit can identify fragility;
it cannot override that screen, certify an edge, or promote a winner.

Tests: hand-calculated concentration, empty/all-loss groups, zero-reset streaks,
initial-peak drawdown, no-trade calendar months, removal counts, causal regime
prefix invariance and both-side accounting. Verify saved output hashes and
exact report/ledger recomputation; independent code/results review. Preserve
all pinned parent artifacts and stopped collector. No training command needed.
