# One-time development transfer of frozen Tree60 candidates

Continue v4.56's already frozen conditional step: both thresholds are active
(h4=20bps,h16=40bps). Load only the final saved models; no fits, no threshold,
feature, seed, checkpoint or horizon selection. Use BOTH candidates unchanged.
Source/checkpoint hashes and protocol must be pinned before loading validation.

Evaluation: v4.11 validation 2023-12-13 00:30 through2025-03-06 21:00UTC,
43187rows, SHA256 from dataset_manifest. Previously used for PPO development,
not an untouched confirmation. No test or September reserved outcomes opened.
Feature order, clipping/dtype and historical funding remain identical. First
opportunity index48, step=horizon, entry=t+1, exit=t+1+h within dataset. No
position overlap, no terminal extrapolation. Taker5bps and crossing1/5bps/leg;
same actions at both costs. No portfolio compounding or margin simulation.

Three equal chronological index thirds (floor(n/3),floor(2*n/3)); assign trades
by decision index, report boundary-spanning trades instead of dropping them.
Month grouping is decision UTC month, including all no-trade months. Report
pooled/third/month trade counts, long/short, gross, fees, crossing, funding/net,
median/streak/closed-trade DD/top5 sensitivity, same-time LONG/SHORT controls.
HOLD remains0. These partitions and drawdowns are descriptive, not independent
experiments or account risk. Publish all results together, no reruns to tune.

Fixed gate inherited verbatim from v4.56: >=60total trades, >=10each third,
net positive in each third at BOTH costs, pooled net beats both same-time
directional controls at BOTH costs, stress net remains positive after removing
top5 positive trades. Gate only motivates separate reserved-data design;
failure closes this transfer study, not proof that no strategy can work.
No new sweep or relaxation. Original v4.53/v4.55 gates remain failed.

Verify raw file hash before environment creation, feature order, candle grid,
model/settings, reloaded prediction/action equality, scalar accounting for
every selected trade/side/cost, saved artifacts, exact full replay. Source pins
before/after; refuse overwritten output. Record evaluation access in manifest
before loading data. No fits/collection/orders/production changes.
