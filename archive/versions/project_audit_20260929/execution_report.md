# Execution and evaluator audit — 2026-09-29

No newly identified cash-accounting error explains the final v4.7 validation loss. The final 523 recorded trade P&Ls reconcile to the $2,340.02739 account loss within $0.000001. There is a real but small unnecessary gap surcharge, a consequential training-endpoint contract concern, and several reporting/input-validation defects. Correcting those is justified; restored profitability is not demonstrated.

Scope: the complete current `trading_env.py`, `trading_evaluator.py`, `evaluate.py`, and `artifact_contract.py`; relevant training factories/callbacks, prior v4.0–v4.7 reports and regression tests; saved final validation trades/equity; bounded synthetic checks. No new policy evaluation or training was needed for this report. The active dropout comparison, root production code, datasets and models were not changed. Diagnostic environments suppress realtime trade logging.

## Confirmed execution bias: gap surcharge without an economic price gap

`trading_env.py:724` can clamp a newly activated long trailing stop exactly to the current close (short counterpart at 727). The following candle's open can equal that stop; the inclusive condition at lines 661/668 then labels the exit `gap_sl`. Lines 459–460 multiply slippage by 1.5 solely because of that label, independently of the actual price gap. This is in addition to the conditional actual-gap multiplier in `_get_slippage` at lines 366–367.

Synthetic reproduction: long enters at 100, a safe candle reaches 102 and closes at 100, and trailing freezes for one bar only in the fixture. The new stop becomes 100. The next candle opens at exactly 100; exit slippage is 0.15 per unit rather than the ordinary stop's 0.10. The fixture demonstrates an extra approximately $1.199 charge with no discontinuity in price.

All **17** final-model `gap_sl` exits occur at age **49**, immediately after the configured 48-bar trailing freeze. Their actual open-to-previous-close movement ranges only from **−0.001518 to +0.001751 basis points**, mostly exactly zero. Removing just the label-based extra factor from these observed exits improves their net P&L by **$17.77949**, holding quantities and all other execution events fixed. It is a small, active bias, not an explanation for a $2,340 loss. A targeted fix should distinguish crossing an active stop at the open from a materially discontinuous opening gap, applying a surcharge only to the latter under an explicit calibrated rule. Test equality at the close for both directions.

## Two actual dual-hit bars do not resolve the loss

The prior eight baseline rollouts had no simultaneous SL/TP hits; that did not establish none exist for every policy. Reconstructing the final policy's brackets finds **two** final trade exits where the candle contains both live levels. The proximity-to-open heuristic at `trading_env.py:682–706` chose SL in both. OHLC cannot establish which barrier was reached first; the heuristic is an assumption, not a confirmed accounting bug.

| Trade | Candle timestamp | Actual net | Optimistic TP net | Improvement |
|---|---|---:|---:|---:|
| 491 | 2025-02-07 13:45 | $6.31879 | $27.41937 | $21.10058 |
| 520 | 2025-03-04 14:45 | −$20.02793 | $31.52379 | $51.55172 |

This favorable calculation uses each observed entry price and quantity, the fixed target, the entry taker fee and target maker fee, zero target spread/slippage as implemented, and unchanged other trades. Together with the known false-gap surcharge, the most favorable correction of **these events** is **+$90.43179**. The account would still lose **$2,249.59560 (−22.495956%)**. It removes only **3.86456%** of the recorded loss. This is neither a tradable strategy nor a policy replay nor a global upper bound on other possible policies.

## Episode-end settlement and continuation semantics need an explicit choice

At `trading_env.py:842–855`, random horizon limits, data-session ends, and dataset ends return `truncated=True` after forcing open positions closed. The terminal observation is flat and on cooldown. A synthetic pair with identical pre-action observations and different hidden episode limits returns the same approximately $10,017.96 marked equity but different post-action states: one retains the position, the other forcibly closes it. Both expose the same market candle. The remaining episode time is not part of the observation.

The installed SB3 vector wrapper flags this as `TimeLimit.truncated`; RecurrentPPO adds `gamma * V(terminal_observation)` to its rollout reward. That bootstrap is the library's intended behavior for a continuing task cut by an external time limit. It is not automatically a bug. The concern here is that the environment changes the economic state at the limit, then bootstraps the resulting post-liquidation state as if the task continues. At a missing-data or dataset boundary, no valid next candle exists in that episode.

The intended contract must be chosen deliberately: a settled finite episode should have terminal value zero and, if its finite remaining horizon is part of the task, expose that horizon; a continuing rollout cutoff should bootstrap a valid continuation state without silently introducing an artificial exit. Session/data boundaries need separate handling. Frozen-checkpoint value/GAE measurements are owned by the learning audit; profitability from such a training correction requires a new controlled run.

Analytically, the current random-reset sampler yields expected episode length **1,137.63 transitions** under the 500–2,000 uniform cap. **15.478%** of sampled episodes reach a session endpoint by the cap; **6.734%** have fewer than 500 available transitions. These are exact reset-distribution calculations over the current training sessions, not historical trajectory counts.

## Reporting defects, with no effect on cash P&L

* `trading_evaluator.py:200–207` counts positions after the candle's stops and terminal settlement. A one-candle trade that opens and stops is reported 100% flat. Final reported exposure is **28.921410%**, versus **30.132450%** intervals beginning with exposure, a **1.211041 percentage-point** difference equal to one missing exit interval per trade. Exact intrabar time exposure remains unknowable from OHLC. Either name the existing quantity end-of-bar position occupancy, or separately record exposure at the beginning of each interval.
* `trading_evaluator.py:252` uses arithmetic annualized mean return for Calmar; `evaluate.py:259` uses CAGR with an off-by-one observation count. The final saved Calmar is **−0.887266**, whereas CAGR over 43,186 transitions divided by MDD is **−0.803834**. Unify both entry points around one documented metric function. Selection uses total return divided by drawdown directly and does not use this reported Calmar.
* Both evaluators calculate Sortino from the standard deviation of only the negative returns, which differs from target downside deviation over all intervals. With a zero target and all-period downside RMS, final Sortino is **−5.198456**, versus reported **−2.789263**. Document the convention and denominator; this is a risk-report definition issue, not an account-loss cause.

## Cleared within the scope of this audit

* Cash, locked margin, long borrowing, short P&L, entry/exit fees and funding match independent equations on the synthetic paths in `forensic/accounting_report.md`; zero-cost long gains and short losses have correct signs.
* Current configured reward is exactly 100 times log equity change, apart from the explicit insolvency/clipping guards. Staying flat earns zero; no hidden inactivity penalty is present. Current entry shaping and funding are zero.
* An action is applied at observed close t; only candle t+1 triggers stops. Existing stop levels precede the candle, trailing changes activate on the next candle, target stays fixed, and protective exits ignore the trailing freeze. Short counterparts and causal cost inputs were inspected and covered by prior tests.
* No position overwrite, reversal on opposite OPEN, duplicate entry or duplicate close occurs under the configured one-position state machine. There is no CLOSE action.
* Both evaluation entry points use the same configured execution kwargs and retain terminal info snapshots across vector auto-reset. Saved artifact contracts verify ordered features, execution settings, source hashes, normalizer identity and dataset registration.

Remaining fill assumptions—execution at an observed candle close, deterministic maker fills on target touches, stop slippage, ATR-dependent spreads, no order-book/liquidity limits and no actual funding series—require calibration to the intended trading venue. They are not demonstrated coding defects whose repair would restore this run's profitability.

Evidence: `execution_evidence.json`; reproducer `tests/full_audit_execution.py`; detailed independent accounting tests and step traces in `forensic/`.
