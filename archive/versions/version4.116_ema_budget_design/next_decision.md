# Next task — awaiting user approval

Task: Implement the reviewed fixed longer-budget EMA comparison in a new isolated version.
Objective: make protocol.md executable and verify that budget extension, observational prefix checks, checkpoints, evaluations and cooling preserve the intended paired experiment.
Priority: High.
Thinking Level: High. Recurrent continuation/RNG isolation, metadata contracts and economic gate implementation require careful integration, without introducing a new scientific hypothesis.
Reason: design fixes the unresolved budget question and addresses the independent review's prefix-verifier RNG risk. The remaining work is executable correctness/readiness, not another design search.
Training Required: No market training. Synthetic integration tests only; no approved marketrun in this task.
Code Changes: Yes, version-local runner/tests/monitor only; production scientific behavior unchanged.
Expected Evidence: exact constant-schedule prefix and uninterrupted-versus-instrumented continuation tests; complete six-cell synthetic lifecycle;108unique/126actual evaluation arithmetic,384pair endpoint schedule, budget/cooling/I/O and nooverwrite guards; independent artifact-bound implementation readiness, sealed sources/input identities and one reviewed runnable command/current ETA for subsequent approval.
Approval: explicit user approval required for this implementation task. After readiness, seek separate approval for the actual six-model marketbatch. Do not infer either approval from the completed design authorization.
