# Execution-clock research adapter

Implemented in experiments/execution_clock_adapter.py. Production trading_env.py,
config.py, train_agent.py and old pinned artifacts are unchanged. No fit, model
load, real market data, collector or live order was used in this implementation.

Modes share the inherited77field observation, three unmasked actions, account
valuation, fees and termination. decision_close delegates economic behavior to
the parent. next_open accepts a decision at close t and executes at open t+1
with cached decision equity/cash/ATR and actual reached open. Both use explicit
maker2/taker5bps in the new contract harness. Production defaults remain1/4bps.

## Contract

- Entry notional and2%allocation reserve fixed at decision time; fill cannot
  resize from the reached candle's close, ATR, high or low.
- Separate requested/accepted/executed flags and rejection reasons, decision/fill
  indices, actual fill costs and pre/post position snapshots in info['execution'].
  Accepted at decision can still fail at fill if reserve is no longer sufficient.
- Occupied decisions stay rejected even if the position exits in the next bar.
  Existing48bar cooldown remains a decision-time gate.
- New stops/targets use actual fill plus decision-time ATR risk distance.
  Old positions process gap exits; new positions skip the gap that preceded
  their entry but receive normal intrabar SL/TP checks immediately.
- New position age starts at its execution row; entry-bar close has age0.
  This shifts trailing onset relative to a preceding-close entry, an explicit
  consequence of timing rather than an independent hold-parameter change.
- Historical funding remains after intrabar exits; cutoff retains positions,
  terminal/gap boundary settles. Pending orders cannot survive reset/boundaries.
- One position, full deterministic fills, historical funding, zero extra entry
  shaping only. Unsupported combinations reject in both modes.

The stop loop is an isolated parent copy with pending-fill insertion and a
new-position gap exemption. decision_close delegates directly to the parent loop.
Source fingerprints and tests must be revisited if the parent is changed later.

## Evidence and limits

Focused coverage includes exact parent-mode replay, long/short literal entry and
round-trip accounts, suffix perturbations, both-hit/stop costs, cooldown, reserve
failure, intrabar exit rejection, old/new gap behavior, funding, cutoffs and reset.
Final focused17tests and full457tests pass. Independent review completed; its
one gap-test sensitivity finding is resolved with a mutation-sensitive test.
See final_focused_tests.log, final_full_tests.log and review.md for receipts.

The contract harness saves16mode/direction/profile traces and8exact parent
replays, with input rows, observation/account traces, source/runtime pins and
completion hashes in registered_check. This is scripted execution, not policy
learning or an economic performance ranking. Flat/gap/stop/both-hit profiles
were hand constructed and cannot estimate market returns.

The inherited parent consumes an RNG draw even at partial-fill probability0;
the adapter now preserves that draw for matched entries. Different entry counts
can still desynchronize implicit random resets. Any paired training protocol must
use an explicit exogenous episode seed schedule rather than assume shared seeds
alone guarantee shared paths.

Same-close and next-open fills remain idealized timing assumptions. Next open
is not guaranteed executable after candle-close delivery. TP maker fills, gap
price improvement, OHLC first-touch heuristic, marked-equity cost assumptions,
offline horizon and incomplete instantaneous stop state remain disclosed limits.
The adapter is not integrated into production or approved for live deployment.

Read-only verification (no training):
```powershell
python experiments/execution_clock_contract.py verify
```

Next: a separately registered production-shaped synthetic learning control
with feasible opportunities under48bar cooldown, matched exogenous episode paths,
signal/null/HOLD/rule controls, fixed seeds/costs/budget and flat/custom separated.
Literal reference economics must pass before fitting. Neither successful software
tests nor the v4.80 synthetic gate establishes real BTC profitability.
