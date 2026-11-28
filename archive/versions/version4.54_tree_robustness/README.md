# v4.54: saved Tree robustness audit completed

Audited all 12 frozen v4.53 horizon/arm groups at both cost assumptions,
without fitting, changing actions, opening protected data or restarting collection.
The original screens remain failed. This descriptive audit retains useful leads
but does not establish profitability or a cause of the original PPO losses.

## Main findings

Tree60 at 1h and 4h remains positive after removing its largest winning trade,
any single calendar month, or any one fold (with trades remaining). Both beat
always-LONG and always-SHORT controls at the same selected entry/exit times.
Their positive observations therefore are not explained by just one winner,
one month, or a constant direction at those times.

| Tree60 horizon | Trades | Net at stress costs | Without largest winner | Without largest 5 winners |
|---|---:|---:|---:|---:|
| 1h | 48 | +1275.49 | +699.37 | -669.59 |
| 4h | 63 | +1566.40 | +812.19 | -1235.24 |

Units are sums of constant-notional trade bps, NOT account return percentages.
Stress costs include 5bps crossing and 5bps taker fee per leg plus historical
funding. Removing winners is hindsight sensitivity, not a tradable rule.

All six nonempty groups become negative after removing their five largest
positive trades. For Tree60, those five account for 58.33% (1h) and 60.50% (4h)
of total positive PnL at 1bp crossing. This flags concentration, but does not
prove that a positively skewed strategy cannot have an edge. Removal counts
and shares for every group/cost are in concentration_supplement.md.

The Tree60 observations are sparse: fold trade counts are 8/40/0 at 1h and
0/41/22 at 4h. At stress costs, median trades are -2.69 and -10.47bps;
longest loss streaks are 7 and 6; closed-trade drawdowns are 462.75 and
907.51bps. These are neither account nor intratrade drawdowns.

Regime dependence is material. At 1h, 42/48 trades occur after a declining,
high-volatility trailing day; that bin contributes +1452.74 stress-cost bps,
while the other six trades total -177.25. At 4h, the four nonempty up/down
and low/high bins contribute +227.56, +943.27, -49.45 and +445.02bps,
respectively (7/7/19/30 trades). The cuts use only past prices and a
pre-fold volatility median. These are descriptions, not new regime filters.

Funding receipts contribute only 19.58 and 20.47bps to Tree60 1h/4h totals;
price outcomes drive most of the net result. Better funding prediction alone
does not resolve the trading task.

Tree62 is less convincing: 1h depends on fold2 and turns negative without
November 2022; 4h turns negative at stress costs and trails same-time SHORT;
12h has only nine trades in one fold and trails same-time LONG. Its shuffled
12h control also has a positive sparse result. No arm is promoted.

## Decision and next step

Retain frozen Tree60 1h/4h as unconfirmed leads. Do not start another PPO
batch or claim a successful model. A bounded next diagnostic can compare
these frozen decisions with timing/exposure-matched controls within the same
historical TRAIN folds, with the randomization and decision criteria fixed
before running. Preserve both horizons and losses; do not optimize timing,
thresholds or regime filters from this audit. This can test whether the
observed timing/direction adds value beyond comparable market exposure.

Repeated reuse of TRAIN means even a favorable control comparison would be
exploratory. A separately specified confirmation with genuinely reserved data
would still be required, without overriding the failed parent screen.

## Verification and artifacts

- Five focused tests and the full 283-test suite passed.
- 79,716 saved action opportunities reconciled across 12 groups.
- 216 selected trade records checked (overlapping arms/horizons, NOT 216
  independent market observations); 3,024 scalar component/control checks.
- Saved actions, costs and parent totals reconcile. Four output hashes and
  exact result/trade/report replay pass. Zero new fits.
- Independent code/results review found no blocker; its presentation note
  was resolved in the separate concentration supplement, preserving the run.

Full tables: registered_audit/report.md. Exact data: registered_audit/results.json
and trades.json. Frozen methodology: protocol.md. Review: review.md.

No user training command is required. Optional read-only verification:

```powershell
python experiments/tree_robustness.py verify
```
