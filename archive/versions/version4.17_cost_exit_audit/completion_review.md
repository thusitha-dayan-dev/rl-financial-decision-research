# Completed cost/exit viability audit

## Decision

The 72 frozen-signal portfolio replays completed and verified. Modeled execution
costs materially overwhelm the modest raw price gains of the original Ridge
signals. The combined-context tree also has a weak regime: its second fold loses
even without fees/spread/slippage. Neither tested full-cost exit alternative
solves the problem. Do not launch another unchanged PPO batch, promote either
exit change, or lower production costs just to obtain positive returns.

No new production reward/accounting bug was demonstrated. This audit supplies
evidence of weak economic edge relative to modeled costs, not evidence that all
cost assumptions match Binance fills or that every possible code path is correct.
No source, data, trained PPO model or production setting was changed.

## Counterfactual portfolio evidence

Historical funding remains active in ALL cases. Signals are the exact saved
per-bar intended actions from current60 Ridge and combined301 Tree, each with its
matching shuffled control. Models were not refitted. The same three TRAIN folds
and $10,000 reset per fold apply; actual position/cooldown gates are re-executed.

| Ridge scenario | Fold 1 net | Fold 2 net | Fold 3 net |
|---|---:|---:|---:|
| Original costs/exits | -10.7233% | -9.1953% | -7.2085% |
| Fees removed only | -6.2708% | -5.3791% | -3.6425% |
| Spread/slippage removed only | -3.1025% | -2.1972% | -0.6731% |
| Fees + spread/slippage removed | +1.6805% | +1.8189% | +3.1135% |
| Full costs, 48-bar holding cap | -9.2856% | -8.7297% | -8.2281% |
| Full costs, no trailing updates | -11.6148% | -6.7182% | -4.8418% |

Removing only one cost component does not turn Ridge profitable in any fold.
When all execution costs are removed, its shuffled control returns -0.5400%,
-2.0485%, +1.2229%; real Ridge does better in each. This is descriptive evidence
of some useful structure, not a significance test or an attainable strategy.

| Combined Tree scenario | Fold 1 net | Fold 2 net | Fold 3 net |
|---|---:|---:|---:|
| Original costs/exits | -8.3629% | -13.1077% | -4.3303% |
| Fees removed only | -3.8767% | -9.5677% | -1.2029% |
| Spread/slippage removed only | +2.5134% | -8.2795% | +2.5007% |
| Fees + spread/slippage removed | +7.3843% | -4.5368% | +5.7410% |
| Full costs, 48-bar holding cap | -8.1837% | -14.0349% | -6.5356% |
| Full costs, no trailing updates | -13.8081% | -15.3201% | -2.7306% |

The tree's second fold remains negative under the most favorable tested
execution-cost assumption. Its no-execution-cost shuffled control returns
-2.5272%, -10.0230%, -0.9893%. Better than shuffled is insufficient to beat flat
cash in all regimes. No real full-cost exit arm passes the predeclared screen.

The cap retains intrabar protective stops and settles at the reached close after
funding at bar 48. No-trailing retains the initial entry SL/TP, original holding
gates and cooldown, suppressing only subsequent trailing updates. Both probes
are limited: they do not rule out better exits, and their entry models were
trained for the original exit payoff rather than these changed outcomes.

## Separate same-path cost accounting

The table below preserves ORIGINAL quantities, entry times and exit times.
Raw PnL uses traced pre-spread/slippage entry and exit prices. It is a component
of the original ledger, not a realizable cost-free portfolio return.

| Arm/fold | Raw price PnL $ | Spread $ | Slippage $ | Fees $ | Funding $ | Net PnL $ |
|---|---:|---:|---:|---:|---:|---:|
| Ridge 1 | 429.62 | 246.13 | 790.52 | 458.27 | 7.03 | -1072.33 |
| Ridge 2 | 336.68 | 167.97 | 689.67 | 397.04 | 1.52 | -919.53 |
| Ridge 3 | 440.12 | 141.89 | 646.11 | 363.07 | 9.90 | -720.85 |
| Tree 1 | 641.47 | 247.06 | 776.72 | 455.49 | -1.51 | -836.29 |
| Tree 2 | -112.04 | 161.50 | 659.99 | 371.38 | 5.85 | -1310.77 |
| Tree 3 | 564.44 | 125.89 | 548.27 | 312.72 | 10.59 | -433.03 |

Net = raw price PnL - spread - slippage - fees - funding, to rounding. Negative
funding means received. Slippage is already in the executed-price PnL: it must
not be subtracted again from prior reported net returns. Funding alone is much
too small to account for the losses observed here.

Adding these costs back to the native ledger would NOT reproduce the zero-cost
replay above. Changed fill prices affect quantity and initial stop/target levels;
exit times and later eligibility can change. Changed fees also change equity and
future sizes. These interactions prevent a unique additive causal allocation of
the final loss between fees, crossing and signal quality.

## What is and is not calibrated

The simulator's fixed 5-bps base slippage, spread formula, stop/gap multipliers
and maker TP fills remain assumptions. This audit does not demonstrate that they
are too high or too low. The previous local historical percentage-band bookDepth
archive does not contain exact historical best bid/ask queues or achieved fills.

Binance provides a signed symbol-specific user commission endpoint; the example
in public documentation cannot establish this account's applicable rate.
[Official commission documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/account#user-commission-rate-user_data)

The public depth endpoint documents bid/ask price-quantity levels and timestamps.
Present-day depth alone would not validate achieved execution across historical
TRAIN folds. No public snapshot was substituted for that missing evidence.
[Official depth documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data#order-book)

See market_evidence.md for the explicit evidence limits and configured formulas.
No credentials, authenticated API calls or live orders were used. Zero-cost
scenarios are sensitivity diagnostics and are not eligible for profitability
promotion, regardless of their positive numbers.

## Verification and remaining limitations

- Frozen plan: docs/superpowers/plans/2026-09-30-cost-exit-audit.md.
- New isolated runner: experiments/cost_exit_audit.py; no refitting/training.
- All 108 regression tests passed; the focused four audit tests also passed
  after explicitly asserting historical funding survives cost-removal cases.
- Tests cover long/short native parity, TP/stop/gap execution accounting,
  independent fee/crossing switches, cap funding ordering/protective priority,
  and no-trailing holding-gate restoration.
- All 12 native arm/fold trajectories reproduce the old equity curves exactly,
  with identical original trade fields and portfolio metrics. This was checked
  during the run and again from saved artifacts.
- All 72 saved portfolios reconcile curves, returns, drawdown, net trade PnL,
  raw/execution identities, entry actions/cooldowns, source folds, changed-entry
  diagnostics and exit screens. Maximum per-trade identity error: $0.0003179.
- Existing v4.15/v4.16 source/data/runtime and artifact fingerprints remain valid.
- 180.9 seconds total, below the five-hour cooling threshold. No interruption
  or recovery; validation and test performance were not accessed.
- Requested independent reviewer could not finish because its usage limit was
  reached. No independent review approval is claimed. Local code review, tests,
  exact native reproduction and saved-artifact checks completed instead.
- This is repeatedly inspected TRAIN data and fixed representative signal
  recipes, with one shuffled control each. It neither establishes statistical
  profitability nor proves all implementation issues have been eliminated.

## Next decision

The next priority is execution calibration and evidence about tradable entry
quality, not another blind model-size/entropy/2M training change. Preserve current
costs until applicable fees and spread/slippage for the relevant order size and
execution style can be supported by observations. Do not request API secrets in
chat; an exported fee/fill record or a locally managed read-only measurement
workflow can supply evidence separately when that work is authorized.

In parallel with such calibration, a future bounded research study can evaluate
whether stronger entry selection can cover full costs using strictly inner-fold
selection and untouched later scoring. Do not pick a higher threshold from these
outer-fold outcomes and call the same folds an unbiased evaluation. If realistic
costs still exceed stable signal gains, revisit payoff horizon/strategy rather
than endlessly increasing training steps. Neither proposal was started here.

Completed evidence can be rechecked without any new training:

```powershell
python experiments/cost_exit_audit.py verify
```
