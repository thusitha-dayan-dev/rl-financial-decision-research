# Production timing bridge audit

Sixteen generated scenarios,116recorded transitions passed literal checks in
the current CryptoTradingEnv. No market files or models were loaded; no training
or production-source changes. This audit maps behavior, not profitability.
Full tests and independent final review are recorded in review.md.

## Main decision

Do not port the successful synthetic16step entry clock into BTC. The production
task has different fills, holding/exit rules, account valuation and state. First
build an isolated execution adapter with an explicit decision/fill contract.
The next controlled variable should be fill timing with fixed other semantics;
eligibility-rule learning must wait until that contract is verified.

## Observed differences

| Concern | Production behavior checked | Successful v4.80 fixture | Implication |
|---|---|---|---|
| Decision and fill | Features at close t; new position fills at that same close plus friction. Generated next open110 still enters at100.085 from close100. | Same-step entry on its explicit synthetic clock | Close execution is an idealized latency assumption; next-open execution needs its own causal contract. |
| Entry availability | Flat/position capacity, age guard and48bar post-exit cooldown; no periodic16bar rule | Flat and phase0 only | Existing guardrails are not the synthetic opportunity clock. |
| Holding | SL/TP may exit after1bar;48controls trailing freeze and new-entry age guard; a position can remain at age50 | Forced exit after4transitions | Credit delay and opportunity occupation differ. No production fixed maximum hold is configured. |
| Cooldown | Exit at1, requests through48blocked; new entry allowed at49 | No post-exit cooldown beyond phase rule |48bars=12h for contiguous15minute candles; not evidence that this setting is too long. |
| Occupied actions | HOLD/LONG/SHORT have identical outcomes on the tested single-position state | Occupied requests ignored | Extra labels still have no execution effect in that state. Prior failed masking experiment remains relevant. |
| Fees | Main config maker1/taker4bps; new examples explicitly maker2/taker5bps | Taker5bps on both sides | Align user rates in a new contract; old source/results must remain intact. |
| Marked equity | Deducts estimated taker exit friction/fees before actual closure | Marks mid with entry execution cost; exit costs at settlement | Reward timing differs even if realized trade PnL agrees. |
| Reward |100*log equity ratio, shaping0 in configured task | log equity ratio, normalized during training | Arithmetic check passed; normalization/credit effects cannot be equated across fixtures. |
| Funding | Reached-close historical event charged only to survivors after intrabar exits | Exposed position pays at phase2 before four-step closure | Boundary convention is explicit but not exchange intrabar reconstruction. |
| Both SL and TP hit | Chooses level nearest candle open; crafted candle selects TP | No intrabar stops | OHLC cannot identify true first touch; this deterministic heuristic is unverified. |
| TP and gaps | TP uses maker fee without spread/slippage; gap-through TP closes at favorable gap open | Taker exit plus adverse slip | Queue/fill and price-improvement assumptions need explicit limits. |
| Stop state | Identical instantaneous observations despite direct valid stop-state change; next candle exits only one branch | Only fixed age/position needed | Current observation is not a sufficient instantaneous stop state; recurrent history may help, not an impossibility proof. |
| Dataset horizon | Identical prefix with5vs7rows changes only account field16:0.2vs1/7 | Known finite128step episode | Legitimate in a known finite task; unplanned future data gaps/end are not available to a live policy. |
| Boundaries | Sampling cutoff retains position; true data end/gap settles | Sampling/end distinction also explicit | Boundary semantics work on tested cases; live horizon contract still needed. |

## Literal accounting and causality

The flat100price long round trip uses2400notional (10000*8%*3), full spread
0.07 (=100*0.0002+ATR1*0.05), and0.05slippage per side. Entry100.085,
exit99.915; taker5bps per side. Independent float64 arithmetic is compared
within0.002USDT because current execution arrays/account operations use float32.
Rewards telescope to100*log(final equity/10000) within the recorded tolerance.
No new reward arithmetic failure was reproduced in these cases.

Changing next-bar outcomes leaves pre-action observations and entry fills equal
for equal-length generated inputs. Changing reached-bar eventual ATR/close leaves
the existing protective-stop fill equal: prior-candle cost information is used.
The horizon alias check separately varies dataset length deliberately. The stop
state alias is a direct internal-state perturbation, not a claim of two natural
histories that the LSTM cannot distinguish.

## Scope and reproduction

This is source inspection plus generated production-environment tests. Full
feature-builder prefix parity, queue/fill realism, liquidation robustness and
actual eligible-opportunity frequencies were not established here. Existing
regression cases cover additional contracts; they do not prove market realism.

Detailed generated inputs/configuration/traces and source/runtime pins are in
results.json. The temporary data are gone; all rows are preserved in that JSON.
The input reader test rejects every path outside this audit's temporary fixture
directory. Prior studies and protected datasets are unchanged.

```powershell
python experiments/production_timing_probe.py verify
```

See [next implementation contract](next_contract.md), [protocol](protocol.md),
[review](review.md), and [progress](progress.md). This is the first production
bridge milestone of the [major plan](../../docs/superpowers/plans/2026-10-07-research-recovery.md),
not completion of the production-shaped learning control.
