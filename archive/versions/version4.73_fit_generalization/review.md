# Independent review

Reviewer: calibration_controls_review. Completed2026-10-07 Asia/Colombo.

## Pre-run design/source

The no-refit frozen-estimator comparison and MSE excess identity were reviewed
before apparent-training predictions were computed. Source checks hash exact
model/label files and parent source/data/runtime recipe before deserialization.
No fit call exists in the diagnostic. Membership/cutoff, labels and calibration/
outer predictions are verified against the parent. Pooling preserves cell-specific
fit means and retrospective oracle means. The reviewer reran six focused tests.

One test-strengthening request: the unequal-weight pooling fixture originally
used all-zero reference means. It was changed BEFORE the actual run to different
fit means10/0 and oracle means11/2 with literal expected MSE3 and baseline3.25.
Final focused tests passed. The final full suite was rerun after this change.
This was a coverage improvement, not a found implementation bug.

## Post-run independent checks

- All36 side/stage metric sets reconstructed from18 saved stage NPZ files,
  including MSE/MAE/bias/variance/covariance/correlation, both skill references
  and the amplitude/alignment identity.
- All12 pooled sets reconstructed from concatenated arrays and row-specific
  fold means/oracles; all12 apparent-fit/later-failure sign patterns checked.
- Independent membership grids and delayed-exit cutoffs checked. Exact parent
  saved targets and calibration/outer predictions reconcile to accepted arrays.
- All20 output hashes,29 immediate pins,50 nested ancestral path-hash entries
  and the exact parent recipe verified.
- Six focused tests independently rerun: pass3.562seconds, including the
  strengthened distinct-fold-means fixture.
- Full-suite log inspected:374 pass61.998seconds. This is the primary agent's
  final run, not an independent second full-suite execution.
- Guarded run log records0 forbidden fit calls. Reviewer did not load estimators,
  perform inference, refit models or read raw TRAIN rows. The primary run and
  exact replay did use the pinned TRAIN feature constructor and saved estimators.

No numerical or implementation blocker. The models have modest apparent fit
but all fail to beat the fixed fitted-label mean in both subsequent stages.
This does not isolate overfitting versus nonstationarity/sampling or establish
neural-network capacity, economic value or a profitable model.

## Report correction

Review identified one factual wording issue in the generated report: stride5
training label windows overlap for the4h horizon, but NOT the1h horizon. The
generator and README were corrected to state this explicitly. Overlapping fold
prefixes remain true for both horizons. Pinned implementation, protocol and
accepted output artifacts were not modified. All other tables and conclusions
were consistent with the independently checked evidence.

Final closure review re-read the corrected generator, regenerated README and
this record. The overlap correction and exact review scope were confirmed;
no remaining discrepancies or blockers. No broad numerical rerun was needed.
