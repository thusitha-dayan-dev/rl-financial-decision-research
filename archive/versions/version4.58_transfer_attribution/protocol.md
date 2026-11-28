# No-fit attribution after the failed frozen transfer

v4.57 is closed: both candidates failed the preregistered development screen.
Do not change models, thresholds or costs, retry validation, or open reserved
test/September outcomes. User authorized continued evidence-supported research.
This descriptive audit separates forecast failure from execution costs and
measures covariate changes; it cannot prove a root cause or select a new model.

Use saved predictions/actions/targets from v4.56 and v4.57 and their pinned
TRAIN/development-validation datasets. Both horizons, all scoring opportunities
and selected opportunities. For gross and funding predictions, report MSE,
skill relative to each final model's TRAIN-label mean, predicted/actual means
and direction accuracy (descriptive, zero included literally). No learned
baseline, no fit, no conditional exclusions or new threshold bins.

On selected trades report forecast net versus actual at both crossing costs,
signed gross, fee/crossing/funding components and wrong-price-direction counts.
Gross loss before fees means costs alone cannot explain that tested loss.
Separate actual funding receipts/payments from forecast benefits. Funding
net prediction at5bps must use the5bps transform; actions remain fixed at1bp.

For each of60features compare TRAIN with validation scoring rows at each
horizon: means/std, TRAIN1st/99thpercentiles, validation fraction outside that
range, TRAIN fraction outside, and abs(feature)>=5 saturation. Report all
features, descriptive extremes and normalized mean shift. No p-values, feature
removal, permutation importance or causal claims from distribution differences.
Use full eligible final TRAIN training rows separately for each horizon.

Verify source/model/dataset/output fingerprints, selected ledger identities,
saved predictions reload already covered by parent replay, pure numeric helper
tests and exact audit replay. No production changes, collection or new models.
