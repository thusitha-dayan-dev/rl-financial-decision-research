# v4.62: selected-trade uncertainty filtering lacks calibration support

Completed the authorized next work: resolved the earlier scoped independent
review backlog and tested whether current frozen Tree60 policies have enough
chronologically separated observations for uncertainty calibration. No new
filter, model fit, outcomes-based selection or protected-data use.

| Horizon | Fold | Calibration selected trades | Distinct days | Seven-day blocks | Later selected trades |
|---|---:|---:|---:|---:|---:|
| 1h | 1 | 2 | 2 | 2 | 6 |
| 1h | 2 | 29 | 6 | 5 | 11 |
| 1h | 3 | 0 | 0 | 0 | 0 |
| 4h | 1 | 0 | 0 | 0 | 0 |
| 4h | 2 | 19 | 8 | 5 | 22 |
| 4h | 3 | 2 | 1 | 1 | 20 |

Each row uses one frozen model. Its first outer half is calibration; its second
half is scoring, with calibration label exits strictly before the split. The
predeclared practical screen required100calibration trades on30days and8weekly
blocks, plus20later trades, in each fold. ALL rows fail. The largest calibration
sample has29trades concentrated on6days. Even this engineering minimum does
not imply independent samples or a formal coverage guarantee.

The available dense opportunities (2490/2490/2493 at1h and622/622/623 at4h)
are NOT equivalent to observed selected trades. Calibrating on all of them and
claiming reliability after conditioning on the rare selected trades changes
the target population. Pooling different fitted models' residuals also would
change the experiment. Neither is used to bypass the failed readiness screen.
Positive-score counts are diagnostic only, not a fallback entry rule.

## Decision

Do not implement the proposed selected-trade uncertainty/HOLD filter from
these sparse samples. There is no justified calibrated cutoff here, and no
claim that filtering would repair profitability. This is a sample/experimental
design limitation, not a discovered reward-function bug or a reason to restart
live collection automatically. Lowering the minimum after seeing counts would
not create evidence.

The current mean-model/filter branch is closed pending a materially different
design. A possible next research family would predict conditional net-return
distributions across a predeclared dense opportunity universe, with distinct
training/calibration/scoring periods and an explicit baseline. Such a model
changes the entry decision itself; it must be evaluated as a new strategy,
not a validated filter for the existing one. Dense rows alone do not guarantee
conditional coverage, independence, profitability or tail support. Specify
the economic/predictive hypothesis and test budget before implementing it.
Do not begin another PPO2M batch, threshold sweep or window search on this evidence.

## Verification

Four focused tests passed, including synthetic complete6fold orchestration
with outcome fields absent and irrelevant corrupt outcome fields ignored.
Full311-test suite passed in39.228seconds. Exact result/report replay and all
3registered artifact hashes pass. A separate literal membership calculation
passes36checks of opportunity/selected counts and purges. No new model fits,
payoff values used, validation, test, September or collector access.

Prior v4.57-v4.60 independent review is now complete within its saved-artifact
scope:61registered hashes,15direct pins and results/membership checks passed;
see prior_review_resolution.md. This v4.62 reviewer attempt hit a service usage
limit, so its own independent review is still pending. Do not conflate these.

The earlier v4.61 review-pending note is superseded for v4.57-v4.60 only. All
old pinned artifacts remain untouched. No new training/background job is running
from this work and no user training command is required.

```powershell
python experiments/uncertainty_readiness.py verify
```
