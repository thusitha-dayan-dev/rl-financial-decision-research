# Single proposed next task — awaiting approval

Task: Design a fixed paired longer-budget EMA comparison.
Objective: resolve how to test the remaining training-budget hypothesis without changing architecture, reward, entropy or features simultaneously. Does the soft/control difference at262144steps persist, disappear or reverse with longer training and adequate trade support?
Priority: High.
Thinking Level: High. The task needs paired reproducibility, valid checkpoint semantics and prospective stopping/economic rules, not a broad architecture search.
Training Required: No for this design task. A later run would require a separately presented fixed resource estimate and explicit user approval.
Code Changes: No for this design task; versioned research documents only.

Reason: v114 found seed42/44 descriptive relative improvements but insufficient support; v115 explains diffuse probabilities and mode-dependent activity without identifying an arithmetic/sampling defect or establishing convergence. User correctly highlighted that262k is earlier than historical1M evaluations. Repeating probability capture or existing entropy/optimizer studies would not answer this remaining budget question.

Expected Evidence: one reviewed protocol with an exact longer endpoint (evaluate feasibility of1048576=64complete rollouts, not an automatic chosen run), paired seeds42/43/44, unchanged control/soft recipes, chronological development partitions, fixed evaluation milestones and no best-checkpoint selection. Decide primary endpoint/economic support rules before outcomes, account for six-cell compute/storage plus5h/20m cooling, and specify which outcome closes or advances this branch. Training-budget response, not asymptotic learnability, is the attainable conclusion. Retain original failed262k gate; no retrospective relabelling.

The saved262k models omit complete environment/RNG continuation state under the original protocol. Do not silently resume them as equivalent to uninterrupted training. Design must choose a valid fresh paired trajectory or explicitly changed continuation experiment and disclose cost; fresh deterministic262k milestone reproduction is a useful integrity requirement if the same runtime/recipe is retained. Scope remains design-only until reviewed and approved. No new replay/fit/data access is needed merely to write the protocol; reuse existing timing/checkpoint/source evidence.

Approval: explicit user approval required to start this new design task. Nothing in this recommendation authorizes a1M/2M run, production change, heldout access, collector or live orders.
