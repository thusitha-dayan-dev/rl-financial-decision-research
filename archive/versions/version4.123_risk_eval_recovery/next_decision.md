# Proposed next task — awaiting explicit approval

**Task:** Design one frozen-PPO apparent-fit versus chronological-development diagnostic.

**Objective:** Determine whether the already trained policies fail economically even on their fitting interval or mainly lose performance on later periods; first establish what existing artifacts already answer.

**Priority:** High

**Thinking Level:** High

**Reason:** This is directly relevant to the user's underfitting question, yet negative later-period PnL alone cannot answer it. v123's exact108-stream matrix scores only later development blocks. v77/v78 synthetic architecture evidence and v96 supervised fit/transfer findings have different objectives and do not replace a frozen-policy economic comparison. Aligning horizons, reset/account state, costs, normalization and outcome interpretation requires careful causal scope, not a larger network or parameter sweep.

**Training Required:** No

**Code Changes:** No for this design-only task. Any separately approved executable diagnostic would be version-local; production remains untouched.

**Expected Evidence:** An artifact coverage table and a proceed/reject decision. If genuinely missing, preregister exactly one bounded no-fit replay matrix using existing final policies with their own frozen normalizers, permitted fitting-interval segments and the closest already-saved chronological outputs. Define resets/horizons, deterministic/sampled roles, fixed costs, support and interpretation before reading new outcomes. No checkpoint/seed/segment selection based on PnL, no protected outcomes, no scaler refit, no train-versus-test generalization claim. If existing comparable artifacts already answer the question, reuse them and reject the replay. A poor apparent fit still cannot distinguish absent learnable economic signal from optimizer/representation limitations by itself; a better apparent fit with later failure supports a transfer concern without proving its sole cause.

**Approval:** User approval required before this design task. This proposal authorizes neither inference nor fitting. The current batch's readout and independent review are already authorized and should be completed first.

Postpone new market training, layers, entropy/critic/mask sweeps, risk-field subsets and collection. Preserve v119/v123 failed gates and the scoped completed historical evidence. This is a finite decision deliverable, not a repeat of the broad historical review or an automatic sequence of experiments.
