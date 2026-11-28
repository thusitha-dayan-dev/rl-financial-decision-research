# v155 startup failure: watchdog / constructor interaction

Current: FAILED BEFORE FIRST LEARNING CALL; failure review pending. No market comparison result exists. This successor preserves the failed attempt and prepares a candidate infrastructure repair; it does not authorize a retry.

## Evidence and cause

Controller27276 launched2026-10-19 22:12:44 Asia/Colombo; worker16284 exited70 around22:13:16. The orphan receipt reports `Worker stop requested after controller cleanup failure`. No cleanup_blocked.json exists in the preserved worker inventory; controller cleanup records no error and no unreaped child. Actual process inspection found no Python worker/controller. Resource records remain below worker memory caps and above host floors at the sampled times; they cannot rule out every unsampled event, but the saved exit reason is explicit.

Pinned v113/core.py FrameEnv constructor patches trading_env.os.path.exists to return True while constructing from an authorized in-memory frame. This is the shared os.path module. Installed Python3.14 pathlib.Path.exists delegates to os.path.exists. The concurrently running v155 watchdog uses Path.exists for cleanup_blocked.json; during the override it therefore sees a nonexistent stop marker and exits70. This is a reproducible infrastructure interaction, not evidence of a reward/market-learning failure.

test_watchdog_interaction.py invokes the actual pinned watchdog without scientific modules/data/model imports. With the shared override it reproduces the exact error and exit70; without it the healthy ownership survives. Six pure tests first failed against an unchanged candidate copy, then passed after a localized stat-based marker check. Present markers, wrong controller ownership and permission errors still stop the worker. The candidate is a prospective copy only; v155 sources/pins/outputs remain unchanged. No reward, economics, architecture, observations or PPO settings change.

No files were saved in simple_42, stdout is empty, and required initial artifacts precede the FIT print and learn call in the frozen runner. This places this failure in setup before learning under that control flow; no completed fit/update/evaluation exists. Do not convert missing learning artifacts into a market result. Existing generated usage remains46 transitions/4 Adam calls; the regression makes no model transition or optimizer call.

## Why readiness missed it

Prior tests exercised constructor integration and watchdog revocation separately. They did not force the watchdog's polling interval to overlap the process-wide file-existence override. Shorter generated construction and longer market-frame construction plausibly explain the different exposure, but historical thread scheduling was not traced or timed. The saved failure is consistent with the deterministically reproduced mechanism; the exact failed-thread overlap is inferred, not independently traced. The new regression forces the overlap. Earlier scoped reviews are preserved as historical evidence; their PASS did not guarantee absence of this concurrency defect.

## Accounting and disposition

The failed run's fit_session remained open through interruption. The original protocol explicitly charges an open interval conservatively; no retroactive idle/cooling refund is permitted. At observation active70,507.98735271506 seconds, remaining15,892.012647284937 of86,400. This is already below the mandatory43,200 seconds before the first of three fits. No source-only fix can authorize relaunch under that allocation. No automatic retry or ceiling extension occurred. Heartbeat paused; original ETA invalid.

Finish independent failure/candidate review, then close accounting in a successor receipt with exact elapsed debt through review/closure, preserving the original controller-bound fit_session bytes. A future recovery needs separately reviewed source/runtime/data bindings, fresh readiness/launch receipt and an explicit budget amendment. Standing autonomy does not override the existing no-extension guard. Prior v142 negatives and all other scientific gates remain unchanged.

Proposed bounded recovery allocation for approval:54,000 additional available active seconds from the reviewed incident closure (10,800 maximum preparation/readiness; at least43,200 remaining before first fit), cumulative ceiling equal to exact closed incident debit+54,000. This increases the old ceiling only by the difference; it does not erase prior debt. Same three seeds/fits and45 passes; reuse old controls/51 passes; no extra experiment or automatic retry. Per-fit7,200, original21,600 non-fit reserve, 4GiB total unique physical artifacts including successor/baselines and original cooling/memory rules remain. The precise new total must bind the final closed debit. This is a proposal, NOT authorization or launch readiness.
