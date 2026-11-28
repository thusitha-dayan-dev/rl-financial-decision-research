# Saved cost-hurdle screen and next decision

1 November 2026. COMPLETE: saved-ledger arithmetic checked against the prior verified pooled readout. Primary verification only; no independent-review claim. No fits, model calls, normalizer loads, environment steps or market rows decoded. Original MIXED reference and NO_CONSISTENT_DISCOUNT_IMPROVEMENT gates remain unchanged.

[Full base/stress tables](tables.md) | [Derived values and source hashes](result.json) | [Verification](verification.json) | [Original benchmark](../final_readout/report.md)

## New evidence

Actual executed entry notionals replace the approximate 2,400 USDT denominator. Base PPO fees average 2.203–2.225 USDT/trade; recorded round-trip slippage 2.939–3.017. Thus recorded slippage, specifically, exceeds fees in these pools. Fees plus signed funding plus recorded slippage total 21.50–21.94 bps of entry notional, BEFORE unrecorded spread. Stress subtotal is 34.18–35.72 bps. These are realized, exit-mix-dependent subtotals, not a universal prospective cost model.

Base PPO net deficits are 16.78–27.30 bps; D42/U42 and D44/U44 are 16.78–19.25 bps. Uniform random loses 6.202 USDT/trade, with executed gross -3.977, fees 2.227, recorded slippage 3.029 and funding -0.003. These numbers broadly support the user's per-trade arithmetic, but not assigning all executed-gross losses to friction. Actual BTC raw-price expectancy is not known to be zero. The uniform net SD in the original table is 615.53 USDT at base and 746.45 under stress, across action paths on the same market history.

## Three interpretation corrections

1. **Chronology:** current fit uses rows [0,73133); development blocks start at 73325, 93253 and 113181. They do not overlap this fit. They are repeatedly consumed research development data, not untouched confirmation. Neither greater nor smaller future losses follow necessarily. Sources: [common.py](../../reward_alignment_execution/common.py), [study.py](../../reward_alignment_execution/study.py), [saved windows](../../reward_alignment_execution/data_preflight.json).
2. **Time:** 15 minutes is bar frequency, not a fixed trade horizon. Actual base PPO mean holding times are 6.06–7.20 hours, medians 14–22 bars. The 48-bar rule is a trailing-activation constraint, not a compulsory 12-hour exit. Choosing 48 bars merely because that constant exists would be unjustified. Source: [adapter](../../reward_alignment_execution/adapter.py), saved holding durations in result.json.
3. **Economics:** a negative executed-gross result combines raw-price movement, path/selection effects and execution friction. Ideal driftless barrier arithmetic is a sanity model, not a decomposition of this BTC sample. Spread is absent as a separate saved field. [ExecutionBase](../../reward_alignment_execution/execution_base.py) records entry plus exit slippage separately, but embeds it in executed-price gross already. Subtracting it again would double-count.

## The gate for the next hypothesis

Keep two calculations separate. With Q = sum(quantity × executed entry price):

- Observed improvement needed to reach zero net on the fixed realized ledger = -10000 × sum(net) / Q. This is an arithmetic deficit, not an achievable forecast or a new strategy's hurdle.
- For a raw-price edge target, the full cost hurdle is 10000 × sum(fees + signed funding + slippage + spread cost) / Q. Only the first three terms are quantified here. The known subtotal is a lower bound for this fixed ledger assuming nonnegative spread, not for arbitrary new strategies.
- For an executed-price gross target, commissions and signed funding are the remaining deductions; do not charge spread/slippage twice.

Before fitting a candidate, state its causal conditional signed-return premise, target horizon/exit rule, participation and full base/stress costs in the SAME units. Use chronological development folds and uncertainty/support checks. A credible upper bound on its predictable raw edge below its own applicable cost lower bound rejects that premise. Exceeding an incomplete lower bound does not pass it. Do not reject a different horizon using this old exit mix's cost number. No empirical upper bound on predictability has been established by this screen.

Longer holding can spread one round-trip cost over a larger expected move, but absolute move/volatility is not predictable signed edge. Funding, risk, forecast uncertainty and exit mix also change. Fewer trades alone do not establish positive per-trade expectancy. Maker execution is a separate treatment, not a silent improvement to the proposed signal.

## Completed work and next decision

- Completed: authenticated 852 reference ledgers plus 36 original deterministic PPO streams, 30 label/cost aggregates, actual-notional cost and holding-time tables, primary cross-check against the previous pooled summaries. Prior exact action/equity parity was not rerun or relaxed.
- Remaining: full raw-price cost decomposition (spread missing), evidence for a predictable conditional edge, and generalization beyond consumed development history. This screen answers none by itself.
- Next: design-only select ONE economically motivated entry-signal premise, first mapping it against completed finite-class, neural transfer and regime tests; apply the above cost gate. If no distinct supporting premise exists, REJECT further baseline tuning. No extra training, longer horizon or execution change is authorized by this table alone.
- No new recovery version, guard framework, model test or market replay was introduced. Prior documentation bytes are preserved in baseline_mapping.json. Original scientific evidence remains immutable.
