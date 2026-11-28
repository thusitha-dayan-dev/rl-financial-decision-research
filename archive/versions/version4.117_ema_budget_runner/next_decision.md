# Single next decision: actual longer-budget EMA comparison

This proposal becomes executable only after readiness_review.json approves the current pins and the user separately approves the market batch. Prior approval covered implementation and synthetic verification only.

**Task:** Run the fixed six-model EMA budget comparison.

**Objective:** Determine whether increasing each control/soft fit from 262,144 to 1,048,576 steps changes entry support, net economic results and the unchanged primary gate. Preserve all other scientific settings; first reproduce each v114 scientific prefix exactly.

**Priority:** High

**Thinking Level:** High

**Reason:** This directly resolves the outstanding finite-training-budget uncertainty after v114/v115. High is appropriate for integrity checks and the paired, multi-seed readout; Extra High is not required for executing the fixed reviewed design. No further architecture or hyperparameter search is proposed.

**Training Required:** Yes

**Code Changes:** No

**Expected Evidence:** Six exact 1,048,576-step endpoints; six passing 262,144 prefix comparisons; 384 verified pairs; 108 unique streams plus 18 reload repeats; per-seed primary economic/support decisions and separately labelled within-arm budget response, costs, drawdowns and eligible-entry telemetry. No probability or profitability guarantee.

**Approval:** මෙම task එක ආරම්භ කිරීමට ඔබගේ අනුමැතිය අවශ්‍යයි.

After approval is recorded against pins.json, the reviewed command is:

```powershell
python versions/version4.117_ema_budget_runner/budget_runner.py run
```

Do not run this command before approval is recorded: the execution guard deliberately rejects it. Estimated wall time is 14–18 hours including cooling, derived from v116/resource_estimate.json, with a fixed 24-active-hour / 4-GiB cap and at least 6 GiB free disk required. Cool 20 minutes after each five active hours at a safe boundary, retaining live state. Inspect processes before launch. Any requested follow-up should use observed completion ETA plus ten minutes.

No automatic extension, partial resume, winning-seed selection, holdout release or live deployment follows this batch. A prefix/source/budget failure preserves artifacts and requires a reviewed recovery decision.
