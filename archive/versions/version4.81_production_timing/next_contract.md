# Next implementation — isolated decision/fill timing adapter

The v4.81 evidence selects execution-clock correctness as the next implementation
gate before new eligibility learning. No arbitrary clock interval or model layers
are selected. This document is a specification, not an implemented training runner.

1. Preserve CryptoTradingEnv and its pinned dependencies. Use a new isolated
   research adapter with explicit decision-close and next-bar-open execution modes.
   Account fees use user2/5bps in both modes; record all other settings. Existing
   mode must replay inherited transitions exactly under matched options before
   an alternative can be compared. This is not a production-source patch.
2. At close t, snapshot the requested action and all decision inputs. A newly
   accepted order executes at open t+1 using only features/ATR available at t and
   the reached open; it cannot use high/low/close/ATR from the completed t+1bar.
   Size is determined at decision time with a declared cash/margin reserve and
   rejection rule; do not silently size from subsequent close equity. No hidden
   additional fill lag may be introduced by changing row labels.
3. Preserve inherited position/cooldown eligibility at decision time for this
   first comparison. If occupied at decision t, an exit during t+1does not make
   the previously ignored entry valid. Record requested, accepted, rejected and
   executed actions separately. Keep HOLD/LONG/SHORT and do not mask the policy.
4. Establish new SL/TP from the actual new entry fill and decision-time ATR.
   Process t+1intrabar range only after entry; never apply the pre-entry overnight
   gap to the newly entered position. Existing positions still process gap risk.
   Use one deterministic stop/TP ambiguity convention in both modes for matching,
   clearly label it an assumption, and avoid claiming exchange-quality fills.
5. Preserve historical funding/end/cutoff ordering for the initial timing test,
   recording limitations. Test long and short, up/down gaps, both-hit candles,
   cooldown boundaries, insufficient reserve, sampling and true termination,
   prefix suffix-perturbations and literal fee/cash/reward equations. No market
   reader is required for these contract tests.
6. Add state instrumentation now. A later separately specified live-state change
   must expose or justify sufficient stop/target state and replace unknown
   dataset-end information with a declared live session/risk horizon. Do not
   bundle that behavior change into the fill-timing causal comparison.

Pass condition for this implementation is exact baseline replay and independent
literal alternative accounting/causality, not positive profit. Before any fitting,
freeze a production-shaped synthetic positive-control protocol with signal/null/
HOLD/rule references, matched seeds, fixed budget and costs. Inspect feasible
opportunity counts under48bar cooldown before specifying the cue schedule; do
not design a rule from later BTC returns. Compare flat then custom separately.

Market learning/generalization and independent confirmation remain later gates.
No2M batch, protected-data access, live orders or renewed collection is authorized
by passing software tests. The existing v4.80 result supports this bridge; it does
not establish that delayed fills will improve returns (they may reduce them).
