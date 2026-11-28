# Production timing bridge — no-fit audit

Execute the first bridge milestone from v4.80 next_bridge_design.md. Use the
existing CryptoTradingEnv on newly constructed temporary parquet candles only.
No market rows, model loading, fitting, collector or production-source mutation.
Preserve pinned v4.80 and all prior artifacts. Work in the existing research
branch; new files isolate this audit from the shared historical source chain.

Questions: which clock determines observations and fills; can occupied/cooldown
requests alter execution; does minimum holding delay protective exits; how do
funding, same-bar stop ambiguity, valuation and episode boundaries differ from
the successful fixture; which state depends on offline session knowledge?

Record literal scenarios: same-close entry versus next-open gap; cooldown at
the exact configured48bar boundary; occupied HOLD/LONG/SHORT equivalence;
early protective exit; previous-candle stop cost information; funding at a
reached timestamp with/without an intrabar exit; sampling versus true terminal;
same-bar SL/TP proximity assumption; same observed account but different hidden
stop state; identical prefixes with different known dataset-end horizons.

Use maker2/taker5bps explicitly for new economic examples; retain and report
the production defaults1/4bps. Partial fills disabled for literal determinism,
funding historical with constructed events. Production leverage3, size8%,
SL1.5ATR/TP3ATR and48bar cooldown/freeze retained unless a scenario explicitly
isolates a boundary with its own parameter. All deviations recorded, no implied
production profitability or bug attribution from constructed price paths.

Save traces, independent literal assertions, source/config hashes and results.
Tests must reject corrupted chronology/cash/reward evidence. No diagnostic
changes production behavior. Reruns refuse overwrite. Independent review follows
the full audit. The output is a precise execution/state contract and the next
bounded implementation specification, not an arbitrary16bar gate or new fit.
