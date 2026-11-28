# Independent review record

Reviewer: calibration_controls_review. Finalization date2026-10-07 Asia/Colombo.
Scope is this fixed attribution, not all original market/PPO paths.

## Pre-run

The reviewer confirmed the exact relative-flat convention: flatten now and stay
flat for one interval versus rebalance/continue now and force terminal exit one
interval later. Prior PnL is common. Same-side increment y+S and error
(p-y)+(20-S) are correct; flips have no rebate. The gross-minus-funding proxy
p+20 is arithmetic, not a separately trained forecast.

Concrete source review checked same-side/gap alignment, masks, empty summaries,
concatenated pooling, both-cost delta reconciliation and parent pins. The initial
IO-only fixture was explicitly not counted as numerical integration. A real
synthetic full pipeline was then added, exercising12 forecast cells and24 cost
cells, exact replay and known pooled values; both-side standalone cash-order
fixtures cover price ratios0.8/1/1.2 and nonzero funding. All7 tests independently
passed before attribution outcomes were run (0.522 seconds). No pre-run blocker.

## Post-run retry and completed numerical review

The post-run review conversation was interrupted by a service usage limit. It
was explicitly retried at the user's request, not silently omitted. On resumption
the reviewer reported its independent reconstruction command had completed before
interruption, and freshly rechecked hashes and tests.

Completed independent scope:

- All12 cells: scalar per-interval decomposition arrays, five subgroup masks,
  every subgroup statistic and both-side all-opportunity statistics reconstructed
  without calling attribute() or stats().
- All4 pooled forecasts from concatenated arrays, not unweighted fold means.
- All24 both-cost delta partitions and8 pooled deltas against v4.71.
- Three output hashes and58 source/input/report pins freshly rechecked.
- Seven focused tests independently rerun, pass0.676 seconds.
- Full-suite log inspected:368 pass98.706 seconds. This was the primary agent's
  run, not a second independent full-suite execution.

Added-only counts701/149/697/412 equal continue_parent_hold counts; no removed
or flipped parent exposures. Calibrated4h added net-4179.415962 plus unchanged
boundary credits216.871064 matches the parent delta. Previously identified fold2
episode continuation bias22.344428 equals forecast22.287518 plus rebate0.056910;
the nested forecast decomposition22.269972+0.017546 also reconciles.

No numerical or accounting blockers. No new fits, raw/protected rows, edits or
policies were introduced in review. Parent feature/payoff provenance remains
dependent on previous audits. Prior learning reports were read as historical
evidence; their training was not replayed. No capacity or profitability proof.

## Final prose

Rendered README review completed after numerical signoff. Tables and arithmetic
match the independently checked outputs. One-step forced-terminal interpretation,
MAE/noise limits, dependent selection, tree-versus-PPO distinction and historical
report scope are appropriate. No blocking inference issue. A minor requested
wording change from "biased selected averages" to "observed mean overprediction
on selected intervals" was applied in the generator and regenerated README,
avoiding an implication that conditional bias has been statistically established.
