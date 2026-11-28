# Current decision after reward review

29 October 2026. **Retain cost-inclusive log-equity reward; no reward patch or new training launch is justified solely by this review.** The research task and independent saved-result verification are complete. Standing user authorization remains; no permission request is pending.

The new evidence is measured objective-ordering disagreement on recent saved paths, including all fixed 1,024-step fragments. Discount/GAE/RMS interactions themselves were already known. No actual training advantages or causal effect of gamma were reconstructed. See [report](report.md), [independent result review](independent_review.md).

## One highest-value follow-up

**Task:** Design one matched reward-objective comparison, with a reject-if-confounded decision.

**Objective:** Determine whether a defensible account-growth objective can be compared with the discounted objective without simultaneously changing reward scaling, task boundaries, risk preference, observations or the sampler between arms.

**Priority:** High within the reward branch. The broader lack of demonstrated market edge remains unresolved; this is not evidence that reward design outranks every possible economic hypothesis.

**Thinking level:** High. The difficult work is separating objective, truncation/terminal semantics, normalization and estimator effects. More complicated rewards or more compute are not a substitute for this separation.

**Training required for this design:** No. **Production code changes:** No. Design is already covered by standing authorization; no repeated approval question.

**Expected evidence:** One concrete, nonredundant treatment/control specification or a documented rejection. Better training reward, lower DD from all-WAIT, or passing another supplied-cue task is not sufficient evidence for economic improvement.

## Constraints established by this review

1. Declare the financial target first. Expected terminal log growth is a reasonable candidate, but it is not the same objective as expected dollars, discounted growth or a hard pathwise drawdown limit. A risk coefficient cannot be inferred from the desire for profit.
2. Keep horizon, starts, resets, genuine terminal settlement and any time-to-go observation identical in both arms. The existing 1,024 cap is a sampling cutoff with bootstrap, not a selected economic horizon. Giving only the gamma=1 arm a new finite terminal task would invalidate a gamma-only attribution. Changing both arms defines a new conditional task; historical policies are not matched controls.
3. Keep raw reward, costs, leverage/SL/TP/cooldown, features, architecture, optimizer, entropy/value coefficients and GAE lambda matched. Gamma inherently changes return targets and GAE residual weights; describe that total discount treatment honestly rather than claiming a pure actor-only change.
4. Separate policy discount from return-normalizer discount. A common externally specified fixed reward scale is one possible design, but both arms would need new matched controls under it. Disabling normalization only in one arm is not a clean comparison. Selecting a scale from whichever evaluated path looks best is not allowed.
5. Do not bundle drawdown penalties, extra reward bonuses, new market features, exit rules or a seven-action space. Existing risk fields/current DD do not by themselves encode lifetime max-DD if that becomes the chosen objective.
6. Specify chronological development outcomes, actual executed opportunities and economic/risk criteria before any learning. Preserve original negative classifications. A future genuinely different task needs its own prospective support rules; it cannot rename a failed old gate as a pass. Reserved data is not released by this diagnostic.
7. Reject the comparison if its useful decision cannot be stated without changing several mechanisms between arms, if the continuing gamma=1 value is not well defined, or if it merely repeats synthetic learnability already demonstrated. No automatic market launch follows a design document.

## What is not selected

No repeat sign/bootstrap arithmetic audit, entropy sweep, actor-mask study, stale-state study, reward multiplier sweep, DSR replacement, arbitrary drawdown penalty, RUDDER integration, PopArt integration or larger PPO fit. These are not all disproved; none is selected as a demonstrated remedy by the current evidence.

The source/evidence reviewer independently endorses this narrow design direction and the no-launch limitation. The numerical review remains passed within its scope. A future design's correctness is not pre-certified by that receipt. No task, training, collector or scheduled background work is silently started by this document.
