# v176 isolated false-gap correction contract

User approved the v175 next-task proposal. This work implements a research-only subclass and generated tests; no market/model payload, inference, training, production-source edit, old experiment rewrite, collector or live orders.

## Minimal treatment

Native opening stop selection remains inclusive (`open <= long SL`, `open >= short SL`), at the same raw open, with `gap_sl` label and original priority. Only the extra reason-specific1.5 slippage multiplier changes: it requires a strictly adverse opening discontinuity relative to the prior completed close (long open<prior close; short open>prior close). The ordinary2x stop multiplier and separate absolute-gap>known-ATR multiplier remain unchanged. TP, liquidation, funding, quantities, cash/fee arithmetic, reward, cooldown and trailing schedules are inherited.

Valid gap context requires: enabled gap handling; positive finite prior close, current open, raw fill and active SL; a directionÂ±1; current_step>=1 within raw arrays; raw fill equals recorded open; current open is at/beyond the active SL. Unsupported contexts fail before cash/ledger mutation. Do not require SL to be on the safe side of prior raw close: native stops are set from adjusted entry fills and high friction can legitimately put them across that close. Equality and favorable opening discontinuities both keep the protective exit but omit the adverse-gap surcharge. This explicitly changes that local label component in any non-adverse opening, not only the historical equality fixture.

Comparisons use the stored represented values with strict inequalities, no epsilon/ULP deadband and no recasting of external scalars to collapse differences. Native OHLC arrays are float32. A representable one-ULP adverse opening change keeps the surcharge, including open exactly equal to SL when prior close differs. Float64 inputs that collapse to identical native float32 prices are indistinguishable to this simulator; this correction cannot recover unrecorded source precision.

## Isolation and novelty

Pin the exact original trading_env.py and config.py. Load the pinned parent without changing its module/source. Copy only `_close_position` into the subclass and prove AST equivalence after replacing exactly one surcharge-condition expression. The helper checks the gap context; all other inherited methods remain identical. Fail if parent identities drift.

Earlier tests/audit_profit_restoration.py used an in-memory reason remap and a two-float32-ULP tolerance during one historical policy probe. That prototype is not a current implementation contract and is not rerun. New evidence is a permanent isolated correction, strict equality/one-ULP semantics, symmetric cases, literal cash/fee checks and current parent-method equivalence. Prior v175 local-cost envelope and all negative market gates remain unchanged.

## Verification

Use generated in-memory candle specifications written to unique temporary parquet fixtures. File-reader guards admit only those exact fixture paths; no market parquet is read. No policy/model imports. Tests silence trading file logging using fixture subclasses. Keep generated transitions <=4096 cumulatively across baseline, corrected and independent runs, and <=512 direct generated settlements. Record usage and results in this version. No Adam, learning or additional scientific comparison.

Required cases: long/short equality; genuine adverse gap ending exactly at stop; adverse one/two float32 ULPs; source values collapsing to identical native float32; normal stop; large gap and separate gap multiplier; TP/gapTP; liquidation; data-end settlement; signed historical funding; same-close entries; all48/49 trailing/cooldown boundaries; invalid context rejected before cash mutation. Compare unaffected paths exactly against original. Hand-compute execution/slippage/fee/net values and log-equity reward within existing float32 tolerances. Verify all parent/predecessor identities before/after.

Run failing correction regressions against the unmodified parent, then the corrected suite. Independent final implementation/result review is required. Preserve any failed evidence, no unrequested policy rerun. A passing generated suite establishes local correctness only, not market profit or readiness to mutate a completed comparator. Any future market integration/evaluation requires a separate decision and authorization.
