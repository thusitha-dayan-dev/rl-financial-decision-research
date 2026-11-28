# Independent scoped review — v4.82 execution adapter

Reviewed 2026-10-08. No critical or important findings. The isolated adapter is
consistent with the approved bounded contract. This receipt covers source and
generated evidence; it does not authorize training, market access or deployment.

## Findings

- Minor, nonblocking — `tests/test_execution_clock_adapter.py:97`: the named
  pre-entry-gap exemption test does not distinguish the exemption from ordinary
  stop processing. Its long entry has a stop below the reached open, so the gap
  condition would be false even if the `fill_step` exemption at
  `experiments/execution_clock_adapter.py:140` were removed. A declared friction
  stress fixture placing the new stop beyond the raw open could assert `sl`
  rather than `gap_sl`, including their different costs, and protect this branch.
  The implemented exemption itself is correct by inspection.

## Checked scope

Read the v4.82 protocol, README, progress and review; the v4.81 next contract;
the complete adapter, evidence harness and focused test file; and relevant
parent initialization, entry, spread/slippage, exit and step ordering.

The next-open implementation freezes decision equity, allocation, notional,
fee and ATR risk distance, rechecks reserve and fills from the reached open
with prior-row cost information. Occupied/cooldown rejection occurs before
the reached-bar exit. Entry precedes intrabar stops; only the new entry skips
gap-level exits. Existing positions, stop costs, funding-after-exits,
cutoffs and economic terminal settlement retain inherited behavior. Pending
state is cleared on reset and on step completion. Decision-close delegates
economic behavior to the parent. Fill-row age and its trailing onset shift
are explicitly disclosed, as are execution assumptions and RNG limitations.

Verification performed independently:

- `python -m unittest discover -s tests -p test_execution_clock_adapter.py -v`:
  all 16 tests passed (1.282 seconds), using generated temporary parquet only.
- `python experiments/execution_clock_contract.py verify`: passed, 16 traces,
  8 baseline replays and 48 transitions; completion hash and all current
  source/runtime pins match. This command validates saved traces and pins;
  the focused harness test separately regenerates and compares parent traces.
- All six source/protocol fingerprints in the prior v4.81 results match current
  files, including trading_env.py, config.py and merge_timeframes.py. All 14
  v4.81 artifact paths in its manifest match. Global mutable guidance was not
  included in that prior-artifact comparison.
- `git diff --exit-code -- trading_env.py config.py train_agent.py`: clean.
- Read the completed full-suite log: 456 tests, OK, 37.923 seconds. The reviewer
  did not rerun the full suite and does not infer individual test behavior
  beyond its recorded result.

The saved traces are small hand-built cases. Literal fill, sizing, stop-cost,
ledger and log-reward checks support software correctness within this scope;
they establish neither market profitability nor exchange execution quality.
No models, real market files or training were loaded by this review. No source
or old artifact was edited; this receipt is the reviewer's only file addition.
