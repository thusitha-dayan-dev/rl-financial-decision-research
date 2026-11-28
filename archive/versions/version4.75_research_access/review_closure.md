# Retried historical review packets R1–R5

**Current status, 2026-10-08:** the additional bounded checks at the end of this
receipt supersede the first-pass partial statuses for R2, v4.29 and v4.30.
All five packets now have a completed independent review at the stated source,
pilot-capture and saved-artifact scope. Raw TRAIN feature/calibration generation,
external clock/fill authentication and exhaustive venue verification remain
excluded. The original first-pass report is preserved unchanged; no pending
reviewer turn is represented as completed work.

## Preserved first-pass receipt, 2026-10-07

2026-10-07, Asia/Colombo. Independent reviewer: `/root/recovery_review_backlog`.
Assignment: the five finite review packets in
`versions/version4.74_research_plan/evidence_audit.md`, retried after historical
service-limit interruptions. This reviewer did not author the historical studies.

R1, R3, R4/v4.27, R4/v4.28 and R5 have completed the source/saved-artifact review
described below. R2, R4/v4.29 and R4/v4.30 remain **partial**, with their outstanding
predicates stated explicitly. No whole-project or raw-market audit is claimed.
No finding in the checked scope changes the failed development gates or supports
market-model promotion. Unrelated synthetic learning work does not depend on the
remaining market-evidence checks.

## Evidence and method

The isolated verifier is `scratch/v475_backlog_review.py`. Its final invocation,
`python scratch/v475_backlog_review.py`, exited 0 and produced
`backlog_verification.json` with status
`passed_scoped_numerical_checks_not_exhaustive_audit`. The report SHA256 is
`316fe6f6a1742c103c78aa09741759bc81b012daf39875d0d918c413a2c710c6`.
The report retains exact paths and SHA256 values for 1,594 distinct checked inputs,
including 24 documentary inputs, and separate per-packet numerical counts.
These are file-consistency checks, not external authentication of observations.

Source and protocols were read directly. Numerical checks use saved consumed
TRAIN experiment JSON/NPZ/NPY outputs. The scratch verifier imports no experiment
module. For v4.24 metrics, v4.29 distribution summaries and the exact v4.44 replay,
it compiles explicitly named, reviewed pure function definitions in a restricted
namespace, without executing module imports or top-level code. Independent
calculations separately check MSE/fees, side-ledger algebra, covariance identity
and correlations. Exact replay using an original pure function is distinguished
from independently written arithmetic.

No raw market dataset, parquet or SQLite file was opened or hashed. No protected
test or September outcome was accessed. No estimator was deserialized, fitted or
queried; saved model files were hashed as opaque bytes where completion manifests
listed them. No original full verifier, collector, network request or training run
was invoked. Historical sources and artifacts were preserved. Fresh original
environment trajectories, raw-feature causality and model-prediction reproduction
are outside this review; prior historical checks are not relabeled as new ones.

| Packet | Completion-listed hashes checked | Recursive path-keyed source/protocol/receipt pins checked | Status |
|---|---:|---:|---|
| R1 v4.17 | 151 | 3 | Completed scoped review |
| R1 v4.18 | 331 | 4 | Completed scoped review |
| R2 v4.19 / v4.20 | No raw database hashes | 4 / 5, plus 2 recovery source pins | Partial |
| R3 v4.24 | 88 | 10 | Completed scoped final retry |
| R4 v4.27 | 319 | 18 | Completed scoped review |
| R4 v4.28 | 23 | 22 | Completed scoped review |
| R4 v4.29 | 4 of 5; `trades.parquet` excluded | 26 | Partial |
| R4 v4.30 primary / timing | 15 / 3 | 30 / 34 | Partial |
| R5 v4.44 and direct parents | 2 own; 872 parent entries (553 v4.42 + 319 v4.27) | Exact saved input map reproduced | Completed scoped review |

Counts overlap across ancestry and are not additive unique-file counts. Runtime
version strings and unnamed dataset hashes in manifests were not independently
validated. The source-pin counts include nested path-keyed manifests/receipts;
they are not counts of independent source implementations.

## R1 — native-exit cost and entry-selection research

Read `experiments/cost_exit_audit.py`, `experiments/entry_selection.py`, the two
2026-09-30 protocols, both `completion_review.md` files, manifests/results and
the relevant prior saved v4.15/v4.16 outputs. Read the prior fit-mask and screen
definitions for strict two-exit purge and progression semantics.

For v4.17, checked all 72 scenario/arm/fold portfolios, 16,986 trade records and
all 12 native curves against the prior saved curves exactly. Original trade
fields and portfolio metrics match their prior saved counterparts. Reconciled
equity changes, returns, drawdowns, entry actions, 48-bar cooldown, boundaries,
changed/shared-entry counts, component totals and exit reasons. Independently
checked raw directional PnL, executed-price cost and the net identity; maximum
identity residual was $0.00031789171043783426. Fee/crossing removals have the
expected zero components, cap48 trades obey the duration bound, and all four
full-cost exit screens reconstruct and fail. Source preserves historical funding
and separates changed portfolio paths from same-path cost addbacks.

For v4.18, checked 2,828 saved label-pair memberships, 36 purged inner/outer fit
memberships, all 12 inner-only decisions, 96 inner and 24 outer portfolios.
The two inner boundaries are reconstructed from the purged prefix; both saved
native exit indices precede each fit's scoring boundary. Predictions imply the
saved actions at each threshold. All selected outer arms are HOLD. Reconstructed
the screens, which fail. Reconciled 21,715 trade fee records to maker2/taker5 bps,
including TP maker exits; maximum fee residual was $0.00000037057325252831674.
Source persists threshold choice before outer fitting/evaluation.

**Disposition:** completed independent source/saved-artifact review, no actionable
discrepancy found in this scope. Native equality means equality of retained
artifacts, not a new environment execution. No fresh label generation, model
reload, feature provenance audit or public-depth probe validation was performed.
Historical fees, fill realism and actual funding observations remain upstream
assumptions. HOLD is a null result; zero-cost cases are sensitivity diagnostics.

## R2 — early execution recorders and timing quality

Read both recorder sources, `depth_metrics.py`, `collector_status_recovery.py`,
the v4.19/v4.20 READMEs, manifests, summaries, two restart receipts and the v4.20
status-lock recovery receipt. Read v4.21 and v4.36 READMEs to distinguish later
corrections from retrospective approval of earlier collection.

Checked two summary records and three stream summaries: REST attempt/parsed/
usable/error counts, scheduled-slot coverage, sampled-move partition counts,
WebSocket received/unique/duplicate counts, lifecycle total, occupancy and
edge-inclusive gaps. The exact shared deadline holds: 86,400 seconds for REST,
84,438.74694418907 seconds for WebSocket. Checked both restart receipt gaps from
their recorded timestamps and preserved deadline. Recovery source pins match;
the status-lock receipt's original-manifest link and deadline match. This is
summary/receipt consistency, with **zero raw records and zero raw database hashes
checked**.

Source review confirms bounded original deadlines, reconnect session recording,
bounded status-write retry and the separation of displayed book costs from fees,
achieved fills, queue priority and actual one-way latency. REST analysis reuses
recorded quality flags; it does not independently regenerate all historical
quality decisions. v4.21 explicitly corrected raw-clock verification and backward
clock handling in its later analysis. v4.36 corrected a different feature reader's
receipt-clock joins/rejected-quote/freshness handling. Neither is blanket closure
of v4.19/v4.20 raw capture or every causal timing claim.

**Disposition: partial.** No inconsistency found in the inspected source, summaries
or receipts. Raw payload hashes, decoded metadata, quote-quality classification,
clock samples and stream joins remain unverified in this retry because raw market
observations are excluded. Early measurements cannot be cited as independently
validated historical fills. The historical service interruption was retried;
the remaining boundary is scope, not an unperformed reviewer turn.

## R3 — v4.24 fixed-horizon final review

Read the frozen fixed-horizon protocol, `experiments/fixed_horizon_signal.py`,
README, completion review and accepted run `20261001T184248Z`. Retain the documented
pre-launch no-blocking review and historical supplementary arithmetic check.
The interrupted final reviewer turn is still not described as successful. This
receipt supplies a new, explicitly scoped final retry; it does not claim to
recover the unavailable original conversation's entire requested scope.

Checked all 36 forecast cases, exact three-horizon/four-arm/three-fold topology,
nine saved training memberships, stride47 anchors, strict endpoint purge and exact
nonoverlapping scoring indices. Recomputed every saved metric with the reviewed
pure metric function and independently checked MSE and the signed-return fee
hurdle. Reconciled all six failed screens and the README's 18 real cases: zero
positive MSE-skill cases and three positive fee-only hurdles.

**Disposition:** completed scoped final review, no actionable discrepancy found.
Targets are close-to-close mathematical outcomes; the fee-only hurdle omits
funding/crossing/achievable execution. No raw target generation, causal feature
verification or fresh model reload was performed. No profitable candidate follows.

## R4 — four distinct selector/rule sub-reviews

### v4.27 selector — completed scoped review

Read the protocol and full selector source. Checked 72 inner memberships and
prediction arrays, 360 threshold/window ledgers, 36 saved decisions and 144 outer
selected/zero/cost ledgers. Reconstructed strict thresholds, primary-cost selection,
tie-breaking, exact delayed scoring boundaries and preserved stress actions.
Checked saved gross/fee/crossing/funding/net identities, including adverse fills
and actual exit/entry fee ratio. Thirteen of 18 real cases HOLD; all five trading
cases lose. All screens fail.

The source's funding prefix slice implements entry < event <= exit. Its training
label remains close[t+h]/close[t], while execution enters at t+1; the README and
protocol disclose this mismatch. It is not a pure threshold-only intervention.
No new raw funding slice, feature or saved-model reproduction was attempted.

### v4.28 breakout — completed scoped review

Read the protocol, rule source and README. Reconstructed all six recipe/fold
schedules from saved signals; checked delayed 96-bar holds, boundary ownership,
97-bar decision spacing and all 100 seeded direction permutations per fold.
Recomputed all 1,260 recipe/cost/fold/control summaries and four screens. Costs
reconcile through independent saved-gross/fee/crossing/net algebra. The two recipes
produce 740 recipe trade records but **370 distinct trades**, with identical
indices/directions. The saved signal arrays contain 3,294 channel signals and
12 removed by volume confirmation. All gates fail.

Source uses a shifted 96-bar channel/median excluding the decision bar and strict
conditions, as registered. Raw OHLCV signal regeneration is excluded; this is
source-plus-saved-signal scheduling review. The positive low-cost pooled total
does not overcome two losing folds or the matched-control screen.

### v4.29 trade attribution — partial

Read attribution source/protocol/README. Reconstructed 24 complete pooled/fold/
direction distributions at both costs for the same 370 trades from v4.28 NPZ
outcomes, including profit factors, win/loss counts and top1/5/10 concentration.
The positive low-cost total becomes negative without its largest winner.
Summary-level month/partition count and net totals cover the pool; all six
partition screens reconstruct and fail.

The only saved per-trade feature/timestamp ledger is `trades.parquet`, which was
not opened or hashed. Therefore exact UTC-month membership, individual trend/
volatility/volume partition membership and the raw-derived volatility cutoff are
**not independently reverified**. Source definitions are causal through t and
calibrate before the first fold, but source inspection is not numerical membership
reconstruction. Distribution/concentration claims have scoped independent support;
the full attribution packet remains partial. No hindsight filter is endorsed.

### v4.30 funding and supplemental timing — partial

Read both protocols, both sources and README. Reconstructed the three primary
schedules from saved signals and all 630 primary control/cost/fold summaries.
Checked all 95 distinct primary trades are LONG; always-LONG and count-preserving
direction permutations are necessarily identical. Both primary screens fail.
The saved September confirmation plan remains `not_opened_train_gate_failed`,
with `data_loaded:false`. This verifies the retained gate record, not a global
audit of all historical data access.

For the supplemental study, checked all 300 saved schedules for counts, fold
boundaries, nonoverlap and matching modulo-96 bar phases (the saved contiguous
15-minute-grid assumption). Recomputed six fold/cost reference distributions and
two pooled distributions from their 100 saved placebo totals, including medians,
95th percentiles and fractions below the candidate. Source delays a settled event
by one decision bar then another entry bar; the triggering settlement cannot be
earned by the new position. The timing protocol is explicitly post-result and
its sequential constrained sampler is not uniform or an exchangeable test.

**Remaining:** the 2,286-event calibration, primary signal's actual settlement
membership, timing schedules' eligible-settlement membership, independent UTC
timestamp mapping and cashflows of the 600 timing cost cases require excluded raw
funding/price observations. Their historical verifier claims were not rerun.
Primary saved-array accounting and failed gate are supported; the full timing
and causal signal packet remains partial. September is still reserved, not released.

## R5 — v4.44 saved forecast attribution

Read the attribution protocol, README/full source and saved audit. Replayed the
entire reviewed pure saved-array audit exactly: 72 forecast cases, all 288 parent
selected/zero ledgers, selection decisions, saved inner entry rates, aligned truth
versus LONG gross, SHORT symmetry, scoring membership and delayed training purge.
All 872 listed parent hashes and the two own output hashes match. The exact
result and saved input map reproduce.

Independently recomputed 72 covariance/error decompositions and Pearson
correlations and 432 side ledgers (including the prior-training-mean control).
The aligned real cases retain 16/18 positive correlations, 1/18 positive MSE skill,
15/18 positive gross zero-threshold cases and 0/18 positive stress-net zero-threshold
cases. The two positive selected cases remain sparse; no threshold was changed.

**Disposition:** completed independent scoped source/saved-array/report review,
no actionable discrepancy found. This closes the additional disclosed peer-review
gap for this attribution scope. It does not reopen models, independently validate
raw features/payoffs or turn a descriptive decomposition into causal proof of
scaling error, original PPO failure or profitability.

## Finding disposition and remaining debt

No new numerical discrepancy was found in completed checks. Material historical
limitations are retained: changed native replay paths, target/execution mismatch,
unverified achieved fills, concentrated returns, degenerate direction controls,
post-result timing controls, sparse selected trades and reused TRAIN history.
No old report was edited to erase a service interruption or expand its scope.

R2 raw timing-quality review, R4/v4.29 row-level partition membership and
R4/v4.30 raw settlement/timing-cash verification remain open. Dependent claims
must retain those exclusions. Completion of the immediate review retry is not
completion of those broader predicates. It does not block independent synthetic
control work or release any protected evaluation data.

The separate v4.74 ledger's later closures (v4.57–60 via v4.62, v4.62 via v4.63,
v4.52 final receipt, v4.65 retry, v4.72 retry) are outside this agent's R1–R5
assignment and were not independently re-audited here. Their recorded closure
scope should be preserved centrally rather than reopened from stale earlier
README wording.

## Additional bounded review — closed 2026-10-08

The coordinator clarified the permitted scope to include the already-consumed
v4.19/v4.20 pilot captures and v4.29 derived trade ledger. This supersedes the
first pass's conservative exclusion of every SQLite/parquet file. Whole raw or
processed market datasets, protected test and September outcomes remain excluded.
The completed first-pass checks were not rerun. The additional command was
`python scratch/v475_backlog_review.py --supplement`; it exited 0. Its retained
report is `backlog_verification_supplement.json`, SHA256
`6ff6c6ea03cfe0b0ed617643d274b32dd5a6856bb53636649c2477ff7538a3bd`.
It contains 30 additional source/output input hashes plus the three newly checked
capture/ledger hashes below. The original report retains its earlier SHA256
`316fe6f6a1742c103c78aa09741759bc81b012daf39875d0d918c413a2c710c6`.
The supplement's date field records the 2026-10-07 launch; its completed output
was collected and this final receipt written on 2026-10-08 after service resumed.

Before payload reads, inspected exact paths, file sizes, capture metadata/time
ranges and the derived parquet schema. Captures cover the completed Sep30–Oct1
pilot, and the 370-row ledger covers consumed Feb2022–Nov2023 TRAIN decisions.
SQLite access used URI `mode=ro&immutable=1`, query-only mode, zero-length WAL
checks and `PRAGMA quick_check`. Before/after full file hashes match. No collector
was started or original artifact overwritten. The saved checkpoint/model files
were not loaded; no model fitting or new outcome evaluation occurred.

### R2 — completed scoped recorder/timing-quality review

The v4.19 capture contains 8,722 records. Checked all 8,714 non-null raw payload
hashes, recomputed all 102 clock samples from raw server-time responses and
request/receipt/monotonic-duration metadata, and reproduced all 8,612 parsed book
metrics and recorded quality predicates. For each book's recorded clock offset
and uncertainty, matched a previously seen valid clock sample within the required
age; rechecked exchange-event monotonicity, request wall-clock jumps, freshness
and future-event bounds. Reproduced every summary field, including coverage,
gaps, sampled-move bins, notional book-walk quantiles and clock quantiles.

The v4.20 capture contains 2,041,077 records. Verified all 2,041,034 non-null raw
payload hashes and decoded stream records against retained metadata, including
depth schema/book validity, aggressive trade direction/notional and mark/index
funding context. Checked receipt deadline and monotonic ordering in all 12
session/stream sequences. Reproduced all three stream summaries, trade-flow
totals, lifecycle counts, duplicate/backward counts, occupancy and gaps. Neither
database changed during inspection.

| Capture | Before/after SHA256 |
|---|---|
| v4.19 `observations.sqlite` | `a567ec57b52f5fafeedbd8ef35a061e68d392592bf61210012b564697e07db0e` |
| v4.20 `events.sqlite` | `c8ad54d233e40ff5313498fa9db144d6e47a44657ba20c4d41be6cbcb869db3e` |

No discrepancy found. This completes the requested bounded retrospective
recorder/source/timing-quality packet. It is not external time authentication,
reconstruction of unlogged between-request clock drift, exchange completeness
or proof of achieved fills. The saved quality decision's clock identity was
validated against prior recorded samples; the recorder's unlogged internal
clock-selection state was not replayed. v4.21's later cross-stream quote-delay
analysis was not regenerated, and v4.36's separate reader correction remains
distinct. These are explicit evidence limits rather than an unfinished review
turn or implied historical-fill calibration.

### R4/v4.29 — completed scoped saved-ledger attribution review

The 370-row derived `trades.parquet` matches its previously unchecked completion
hash: `a879ba54a793e5b698b4d3c1b66674e5e17d398590c79f6cec5e75327e7f25fc`.
Checked every decision index/direction against the saved primary v4.28 schedule,
all 3,700 component comparisons (370 trades × two costs × five components), and
370 decision/entry/exit timestamp triplets. Delays are 15 minutes to entry and
24 hours from entry to exit, with one consistent index-to-UTC time origin.

Recomputed the full attribution result from the saved ledger: all monthly,
direction, fold and pooled distributions and all 1,110 memberships in the three
entry-known partitions. The entire saved results object reproduces, including
the frozen cutoff's grouping and all failed consistency screens. This closes
the first pass's missing row-level month/partition membership check. It does
not regenerate rolling entry features or the calibration median from whole
raw OHLCV; source definitions and saved feature/cutoff values remain that
upstream provenance boundary. No discrepancy or new filter recommendation.

### R4/v4.30 — completed scoped saved-payoff timing review

All saved timing decisions share the phase of v4.27's saved 1-hour scoring
grid. Preflight proved that every required hourly segment exists within its
fold. Thus the 24-hour cashflows could be independently reconstructed without
opening market datasets: chain 24 saved hourly exit/entry ratios, multiply each
hourly funding cost by the accumulated entry-price ratio, then apply the original
24-hour entry/exit fee and crossing once. This preserves the original fixed BTC
quantity and avoids incorrectly summing separately charged hourly round trips.

Checked all **600 timing cost cases** (300 schedules × two costs) and all six
primary fold/cost totals by that independent composition. Maximum difference
from a saved net total was **0.000000000120508047984913 bps**. The derived ledger's
consistent index-to-UTC mapping also verifies matching actual UTC decision-hour
counts for all **9,500 timing-control trades**. The earlier checks already cover
spacing, boundaries, direction degeneracy, primary costs, permutation/reference
summary arithmetic and the unchanged failed September gate.

No discrepancy found. This completes the bounded source/saved-signal/payoff
review, including the previously missing timing cash reconciliation. It does
not independently regenerate the 2,286 historical calibration rates or identify
each underlying settlement from raw funding data. The saved signals and hourly
payoffs are consumed TRAIN evidence; their raw event lineage remains an explicit
upstream exclusion. Source review supports the declared settlement/decision/fill
clock, but is not proof of external funding publication timing or calibration
provenance. No protected interval was opened and the failed confirmation gate
remains binding.

### Final disposition

R1–R5 now have completed independent review receipts within these finite scopes.
There is no remaining service-interrupted or unperformed reviewer turn for these
packets. The three first-pass partial statuses are preserved above as historical
progress and superseded only by the exact additional checks stated here. No raw
TRAIN feature/calibration audit, model replay, independent market replication,
venue execution calibration or whole-project audit is claimed. No candidate is
promoted; existing failed screens and data reservations remain in force.
