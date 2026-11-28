Task: Same-study timeout recovery with preserved completed fits.
Objective: Reuse verified3completedcells; freshrestartcontrol43 and remainingcontrol44/treatment44 only after independent recovery-readiness, then registered96passes/readout.
Priority: High
Thinking Level: High
Reason: Partialcell lacks resumable fullstate; safe recovery must preserve matchedscience, originalartifacts and failedattempt budgetdebt.
Training Required: Yes,3fresh1048576step fits, no rerun of completed3.
Code Changes: Yes, successor-local recoveryorchestration/accounting only; no production, reward,architecture,seed or gate changes.
Expected Evidence: Verifiedreuse inventory, resource/budgetfeasibility, independentREADY, full6cell/96pass result and independent finalreview; no automaticfailure retry.
Approval: Separate explicit recovery approval required because registeredoriginalprotocol prohibits automaticretry/partialresume. Existing24activehour/4GiBtotal and7200perfit/21600nonfitreserve remain; reject recovery if remainingallocation insufficient.
