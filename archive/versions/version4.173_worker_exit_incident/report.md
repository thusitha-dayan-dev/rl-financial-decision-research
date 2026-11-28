# v173 worker-exit incident

Status: diagnosis/candidate-fix verification; independent review pending. No recovery or model execution launched.

v172 stopped after seed44 training child PID22204 exited successfully(code0). Controller failure: `psutil.NoSuchProcess(pid=22204)`. The controller was still in fit job2; job3/evaluation was never admitted. No timeout or OOM appears in this failure. All three final model/normalizer pairs and cell-completion receipts exist; hash/endpoint verification is in saved_evidence.json when complete.

The lifecycle loop checks `Popen.poll()`, then polls RAM twice (validation, then log). A clean worker can disappear between those operations. An unhandled `NoSuchProcess` marks the otherwise successful final fit as controller failure. Deterministic mock-process tests reproduced the old failure; the candidate catches only disappearance of the owned PID with a confirmed Popen exit, then applies the normal zero-exit check and cleanup. It logs the same validated resource snapshot once. AccessDenied, resource-floor breaches, a foreign missing PID, an unconfirmed exit and a nonzero child still fail.

The narrow candidate lives in candidate_lifecycle.py; original172sources remain unchanged. Seven targeted tests pass after reproducing failures before the change;31existing guard tests pass against the candidate. This is a tested candidate for recovery, not a changed or relaunched production runner.

An additional bookkeeping issue was found: the implementation manifest included the ephemeral controller.lock, which normal verified terminal release removes. The verifier explicitly reports that exclusion and validates release through execution_closed/terminal receipts. No scientific file or model is excluded, and the old manifest is not edited.

Terminal accounting closed at444706.7728407404 cumulative active seconds, with3600seconds of recorded cooling. Bounded saved-result/failure review is active under172/result_preparations/0000;180seconds conservative orientation will be added to its reviewed final floor. No refunded execution or silent retry.

Scope: operational failure, saved archive/normalizer hashes and declared endpoints. No model loading, inference, new training, TRAIN replay or protected outcomes; full economic/learning conclusion awaits the registered evaluations.
