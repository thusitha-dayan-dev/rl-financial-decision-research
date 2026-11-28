# Proposed bridge — design only, no new fit launched

Purpose: determine whether the useful timing result survives relevant production
execution semantics, and whether a causal entry trigger exists without the
synthetic schedule. Do not copy a16step interval into production.

1. Map the production environment's entry checks, observation/action timing,
   cooldown, min/max hold, stop/TP, sizing, equity valuation, terminal settlement
   and funding against the successful fixture. The current trading_env.py already
   checks cooldown and position limits; a flat check alone is not a new repair.
   Use small constructed candles and literal expected ledgers without market rows
   to verify decision-to-execution alignment and cost identities. Pin the sources.
2. Specify a causal eligibility rule from information available before an order.
   Treat existing position/cooldown eligibility as the comparator. Do not infer an
   eligible time from subsequent returns or choose the best interval on validation.
   First audit eligible-decision counts, blocked requests and actual fill timing;
   no held-out/test/September inspection is authorized by this document.
3. Only after that mapping fixes the exact question, register a bounded bridge
   comparison with matched seeds/paths and one changed eligibility rule. Preserve
   signal, randomized-cue/null and HOLD controls, and literal after-cost references.
   Freeze the budget and pass/fail criteria before fitting. If the successful
   flat recipe passes, evaluate the custom network separately as another variable.

Promotion from a synthetic bridge permits a development-data experiment only;
it does not certify a market edge. Historical market-edge and net-cost failures
remain unresolved. No new executable training command is prepared in this design.
