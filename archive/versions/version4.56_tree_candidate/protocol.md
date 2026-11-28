# Tree60 full-TRAIN candidate preparation and data provenance

User authorizes evidence-supported subsequent research without repeated approval.
This bounded implementation extends the frozen Tree60 recipe, not production PPO.
Freeze before fitting: horizons 4/16 bars, current60 features, existing fixed
HistGradientBoosting settings, seed42, two output targets gross return/funding.
Do not select a favorable historical fold checkpoint. Fit the same algorithm
at the end of the available TRAIN history; both horizons remain in the report.

Use v4.11 TRAIN only, 132938 rows. Last labels must exit strictly before the
fit boundary. Reuse target_alignment.common_indices (stride5, first48,
t+1+h<boundary) and selective_horizon.inner_windows at boundary len(TRAIN).
Two inner refits per horizon with only their historical prefix; same delayed
entry at t+1, exit t+1+h and nonoverlapping scoring grids. Same 0/10/20/40/80bps
margin candidates and original inner selection: >=20 trades and positive net
at 1bp crossing in EACH inner window, maximize pooled net/op, tie higher margin.
No eligible threshold => HOLD; never substitute a historical winning threshold.
Report both costs (1/5bps crossing, 5bps taker each leg, signed funding), but
do not change threshold selection to improve stress outcomes retrospectively.

Exactly six multioutput fits (12 scalar estimators): inner0, inner1 and final
for each horizon. Final uses all eligible TRAIN labels. Save models, full
training membership/targets, inner score membership/predictions/payoffs,
decisions and a small fixed TRAIN-prefix reload probe. No final-model in-sample
performance used for selection. Final probe only verifies persistence.
Write both decisions before final models and before loading any evaluation
dataset. Verify feature order, model settings, labels, costs and fingerprints.

Data inventory reads existing manifests/reports and filesystem metadata only.
TRAIN: repeatedly researched. Validation: 2023-12-13 through 2025-03-06 used in
PPO development, NOT untouched. Test: 2025-04-07 03:15:00 through 2026-09-01 00:00:00 exists and
documented structurally validated, no performance in reviewed reports. Absence
of evidence is not a complete access audit; do not claim provably never viewed.
September2-28 2026 is reserved by an older funding-rule protocol whose gate failed;
do not repurpose it or reopen its gate. No protected outcomes are loaded here.

Decision after preparation: if BOTH thresholds are None, stop the current
candidate transfer branch and report why; do not consume validation/test for
an all-HOLD policy. If any threshold is active, proceed to one frozen development
validation evaluation of both horizons, with no fitting/threshold changes.
That is transfer evidence, NOT fresh confirmation. Original v4.53/v4.55 screens
remain failed; preparation never changes them.

For that development evaluation, freeze these criteria now: same cost ledgers,
opportunity grid starting at first valid index48, both horizons including HOLD,
compare HOLD and always-LONG/SHORT at the same selected times, report pooled and
three equal chronological windows, every month and top5 sensitivity. A candidate
may motivate separate reserved-data confirmation design only if >=60 total
trades and >=10 in each third, positive net each third at both costs, pooled
net better than both same-time directional controls at both costs, and positive
pooled net without top5 winners at stress costs. Failure closes this specific
transfer experiment without threshold retries or opening final test. These
are engineering screening rules, not statistical proof or laws of viability.

Reserved-data confirmation is not performed by this module. It requires an
outcome-blind protocol, candidate artifact hashes, execution fidelity audit,
adequate sample/uncertainty plan and one-time use accounting. No trades/orders,
new collection or 2M runs. Existing five-hour/20-minute cooling applies if due.

Tests: purged windows and strict endpoints, unchanged threshold/HOLD behavior,
both cost ledgers and direct cash arithmetic, six-fit orchestration on synthetic
data, exact model reload/replay, immutable files and partial/tampered output
rejection. Full suite and independent review before completion.
