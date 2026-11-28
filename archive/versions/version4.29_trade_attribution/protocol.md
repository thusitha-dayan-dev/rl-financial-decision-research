# v4.29 attribution of the 370 fixed-breakout trades

Authorized follow-up: explain positive/negative components of v4.28, without
retuning the strategy or training a model. Protocol fixed before loading the
individual trade outcomes for this analysis. Prior fold averages are known.

Read only the accepted v4.28 run 20261002T035459Z and pinned TRAIN OHLCV/funding.
Use volume_confirmed once: channel has identical trades, so counting both would
duplicate evidence. Preserve exact entry/exit indices and both cost scenarios.

Produce an auditable per-trade ledger (fold, decision/entry/exit timestamps,
direction, gross, fee, funding, crossing and net bps). Reconcile every component
against saved fold summaries, independently recompute cashflows from raw data,
and verify parent fingerprints. Units are fixed raw-entry-notional bps, not
portfolio return. No stop, leverage, compounding or change in executions.

Describe pooled and each fold: win rate, median and mean, average win/loss,
profit factor, total gross gains/losses, top 1/5/10 winner contributions, share
of total winning PnL, net remaining if those winners were omitted and number
of top winners required to erase a positive total. Omitting winners is a tail
sensitivity diagnostic, not a feasible trading rule or proof the edge is fake.
Report long/short and every decision-calendar month (month UTC as in dataset).

Three entry-known explanatory partitions, fixed now, with both cells reported:
1. Direction-aligned trailing 7-day close return: side*(close[t]/close[t-672]-1)
   >0 versus <=0. Zero goes into nonaligned. Full trailing data before/on t.
2. Trailing 96-bar sample standard deviation of log returns ending at t:
   > median computed only from bars 672..first_outer_start-1 versus <= median.
3. Current volume / median of preceding 96 bars: >=3 versus <3. This is a fixed
   descriptive split; do not search for a better threshold after outcomes.

Show each partition by fold and pooled under 1/5-bp crossing, with counts.
Flag cells with fewer than20 trades as sparse. A cell is 'consistent descriptive
positive' only if >=20 trades and positive net in all3 folds under both costs.
This label is not a hypothesis test or held-out confirmation. No cross-product
of cells, learned filter, favorable-cell portfolio or p-value. Regime cells
do not reschedule skipped trades; subgroup accounting is not a filtered replay.
Show lagged feature definitions and the volatility calibration cutoff.

Create a static scientific plot of cumulative constant-notional trade PnL for
both cost assumptions with fold boundaries, and largest winning/losing trades.
Test concentration calculations including no wins, negative total, empty cell;
future-independence of explanatory features; frozen volatility calibration;
component reconciliation and subgroup count coverage. Full suite before run.
Save raw ledger, all metrics, charts, hashes and a concise conclusion. If no
stable prespecified cell is found, do not invent a new trading filter; report
that these data do not justify a new training run. Validation/test untouched.
