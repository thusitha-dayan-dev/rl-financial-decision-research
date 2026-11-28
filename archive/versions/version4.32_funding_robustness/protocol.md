# v4.32 frozen funding robustness

Plan fixed before reading individual v4.30 trade outcomes. This is a post-result
diagnostic on reused TRAIN, not an independent confirmation or rule search.

1. Reconstruct all 95 frozen trades from v4.30/20261002T042209Z. Verify
   topology, every saved cost component and totals against the parent. Independently
   recompute all components using raw float32 closes and historical funding marks.
2. Report pooled and per-fold distribution, median, win rate, profit factor,
   top 1/5/10 winner concentration and sums remaining after their removal.
3. Assign trades to decision UTC month. Include zero-trade months in the full
   scoring calendar. Report monthly totals and leave-one-month/fold-out totals
   and remaining trade counts, without rerunning the strategy to replace omissions.
4. Report gross, crossing, fees and funding attribution. Report the pooled
   algebraic break-even crossing per leg, using the two frozen cost assumptions.
   This is historical sensitivity, not a forecast of executable costs.
5. Reference already verified v4.30 timing controls for sampling uncertainty;
   do not resample until a preferred ranking appears. No significance claim.
6. Preserve the failed original gate, all thresholds, live collector source,
   model files, validation, protected test and reserved September confirmation.

Use fixed-notional bps, not account returns. Omitting known winners or months is
not executable. Tail sensitivity alone does not prove a strategy invalid. No
intratrade drawdown estimate, new fit, PPO run or new live strategy is authorized
by a positive pooled result here.

Implementation checklist: synthetic failure tests; ledger and attribution;
run once; reproduce artifacts and scalar accounting; regression suite; report
the next decision with limitations and verify the existing collector health.
