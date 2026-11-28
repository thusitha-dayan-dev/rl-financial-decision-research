# Original-path frozen-policy probabilities

Authorized bounded follow-up to v4.88. Three fixed signal sampled streams,
seeds42/43/44, using v487 final checkpoints/normalizers and original v483 sampled
roots. Capture policy distributions during the unchanged original evaluator.
Require all saved arrays, summary and observation hash exactly match v487.
Reconstruct original sampling RNG and validate every sampled action. Record
probabilities only; preserve policy weights, normalizer state and RNG. No fit,
threshold sweep, new evaluation path, checkpoint selection or gate relaxation.

Use original truth/category records from verified v488 replay. Summarize ALL128
opportunities per seed, and the predeclared worst episodes from v488. Split NONE
entries by HOLD argmax versus incorrect argmax; record probabilities, entropy
and per-class confusion. No counterfactual profit or deterministic replay claim
from changing only one action while preserving a sampled recurrent history.

600active seconds including independent numeric audit. Exact artifact/source
pins and exclusive writes; no auto-retry of completed inference. No market rows,
test/September access, production edits or live orders. Independent numeric
review recomputes reductions/RNG/action agreement from saved arrays. Probability
mass identifies policy uncertainty, not the causal effect of removing entropy.
