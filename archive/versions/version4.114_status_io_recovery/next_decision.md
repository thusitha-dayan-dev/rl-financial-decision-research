# Proposed next task — awaiting explicit approval

Task: Frozen-policy entry-decision diagnostic for the completed EMA comparison.

Objective: distinguish changed entry frequency/abstention from changed state-conditioned decision probabilities in the six current policies, and describe the deterministic/sampled gap. This informs whether any further learning-design comparison has a specific target; it cannot by itself establish profitable predictive signal or causal policy superiority.

Priority: High relative to another market fit.

Thinking Level: High. The work requires recurrent replay, eligibility and probability interpretation with strict provenance; no broad architecture redesign is proposed. This is a task-complexity recommendation, not a model benchmark claim.

Training Required: No.

Code Changes: Yes, isolated version-local diagnostic only; no production changes.

Expected Evidence: existing ledger/action analysis first; a fixed maximum replay budget and exact stream list registered before any forward passes; unchanged model/normalizer hashes; exact reproduction of selected saved traces; eligible-state HOLD/LONG/SHORT distributions, argmax margins and executed entry counts separated from ineligible requests. Stop on replay mismatch. Report paired and unpaired state-path limits explicitly. Descriptive selection differences are not causal trade-quality attribution. No thresholds fitted to net returns, additional seeds, market training, feature changes or protected data access.

Why new: v4.114 introduces a verified representation intervention and new six-policy outcome: seed42 trades sharply less, seed44 trades slightly more with a small unsupported positive base net, seed43 remains inactive, and all sampled streams lose. Saved aggregate net/cost/trade metrics do not contain eligible-state probabilities. Earlier v4.13 entry scarcity and v4.89 synthetic/oracle-task original-path probability work answer related questions for different policies/environments, not this soft/control intervention. Reuse their methods and limitations; do not reopen the completed v4.90/91 entropy gate or generic optimizer attribution. Before replay, check whether any saved artifact already supplies each requested quantity and omit redundant execution.

Decision after diagnostic: determine whether these current policies exhibit a specific decision-probability issue worth a separately approved controlled test, or whether there is no supported learning-design intervention and this EMA branch should close. Even a positive descriptive difference is not automatic authorization for another fit.

Approval: explicit user approval required before starting this new diagnostic. The completed batch and its result verification are already authorized. No followup experiment has been launched.
