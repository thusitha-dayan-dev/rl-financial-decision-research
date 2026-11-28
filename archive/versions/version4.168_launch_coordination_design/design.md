# v168 bounded launch-coordination design

Status: design complete, self-reviewed; NOT implemented, NOT independent implementation readiness, NOT launch authority. User approved a narrow design-only revision. Preserve v154 science and every historical debit. The task is to remove the demonstrated open-preparation dependency on an available chat reviewer, not to revisit model experiments.

## Evidence and scope

- v166/readiness_review.json and final_binding_review.json: scientific/operational readiness passed with73puretests; native Job assignment remains a future fail-closed platform check. This is not market-result evidence.
- v167/preflight.json: prelaunch resources and exact bindings initially passed; remaining56434.67310140698seconds at that observation.
- v167/launch approval exists, but no launch-binding PASS, controller, fit session or run exists. Reviewer hit usage limit. v167/closure_review.json confirms no training.
- v167/prelaunch_closure.json:6553.27274322536seconds open preparation plus300closeout were charged. Closed historical debit187724.5259677322, remaining49640.96383410698 under237365.48980183917. No refund or backdating.
- v166/terminal_accounting.py already separates durable execution closure from later independent scientific review. However it requires fit-session/execution bindings and cannot close a prelaunch session with no fit. v166/seal_readiness.py closes a readiness interval; it does not supervise reviewer waits. The missing piece is bounded local ownership of prelaunch/review preparation, plus a launch-binding workflow that does not wait for a new reviewer response after preparation opens.

Source paths above are relative to versions/: v166=version4.166_frontend_budget_readiness; v167=version4.167_frontend_execution. This incident establishes a coordination defect, not a reward/network defect or evidence against profitability.

## Alternatives and decision

1. Repeatedly add small time allocations and retry the same workflow: REJECT. It preserves the dependency that consumed the last allocation.
2. Remove independent review or erase past waiting: REJECT. Both invalidate registered safeguards/history.
3. Complete human and independent decisions before a short locally supervised launch transaction; automatically close bounded preparation when no decision is available: RECOMMENDED. Reuse existing execution containment/accounting; add only the missing no-fit preparation path in a successor version.

No promise that review availability can be reserved. A reviewer acknowledgement is only a current observation. If unavailable, leave the experiment closed. No GPU/model job is started to wait for approval.

## Proposed states and ordering (prospective only)

CLOSED -> PREPARING -> CLOSED_READY or CLOSED_BLOCKED. CLOSED_READY -> LAUNCHING -> RUNNING -> existing execution terminal path. Invalid/torn closure -> UNKNOWN_UNCLOSED. None of these states are inferred from folder absence or missing PID alone.

1. Before any active preparation, create a durable start marker with boot/wall/monotonic clocks, exact carried debit, purpose, immutable source/protocol/budget identities and one owner. Start a local preparation supervisor before dispatching review or performing lengthy verification. A failure before supervisor startup leaves a charged unresolved marker; never silently backdate it.
2. Each preparation/review segment has a maximum600seconds plus a separately reserved300second closeout. Stop early enough to protect the applicable downstream reserve. It may close immediately on explicit reviewer failure/unavailability, user cancellation or completed work;600seconds is a cap, not a compulsory wait. A delayed assistant response must not be necessary for the supervisor to close. Reviewer latency still counts while PREPARING; only a committed closed interval excludes idle.
3. Preparation supervisor owns no training worker and cannot launch one. It blocks further mutations/dispatch under that lease, verifies no owned preparation children or model workers, retains exact snapshots, and durably writes CLOSED_BLOCKED/CLOSED_READY with observed debit+300tail, reason and evidence. It exits after atomic commit. Reuse reviewed containment and atomic publication patterns, not the execution-only function with fabricated fit files. Permission denial, process ownership ambiguity, power loss/sleep or a failed commit remains UNKNOWN_UNCLOSED and conservatively charged; timeout is not permission to invent a receipt.
4. Freeze review input before dispatch and use a separate append-only response inbox. A reviewer may return after the segment closes. Its response cannot rewrite sealed inputs, reopen accounting or authorize launch. Independently validate and bind any returned response in a new charged segment; report storage/metadata activity separately. Do not label a missing/limited review passed. Late responses are evidence candidates, not automatic retries. A closed local session does not prove that an external reviewer stopped working: retain its dispatch/return/cancellation evidence and conservatively charge any demonstrated post-close work in the next review segment without double counting overlap. Do not claim remote work is free or canceled merely because the local lease expired. Reviewers receive read-only snapshots and cannot mutate the sealed package; only the supervised local receipt-ingestion path can publish an accepted result.
5. Obtain independent implementation/source review once for changed preparation code and state-machine proof. Reuse earlier review/test scope when its exact dependencies are unchanged. A failed review requires correction and scoped re-review; unchanged reward, entropy, synthetic learning and market evidence are not rerun.
6. Independently review a deterministic binding validator and its final authorization-package schema BEFORE launch. After validated CLOSED_READY, request explicit human approval of the exact source/runtime/data/protocol/origin package, execution scope, maximum ceiling and validator identity. The approved schema permits only derived timestamps/current debit/resource observations and fresh process identity fields. No science, seed, count, threshold, retry or ceiling is editable. Independent review must explicitly accept this substitution of deterministic final validation for a new live reviewer roundtrip; it is not an exemption from review.
7. One local launch transaction verifies human approval, scoped review receipts, final source hashes, all carried debt including closeout tails, current resources, storage, no duplicates, and native Job admission. It must launch the single controller directly after these checks; no chat/reviewer wait between checks and launch. Maximum600seconds plus300closeout before controller ownership transfer. Any failure closes preparation and blocks retry. Transfer exact debit/lease without a gap or double-owner; controller retains existing all-worker checks. No compute cooling is credited from chat idle.
8. Training/evaluation schedule, execution terminal closure and independent saved-result review remain unchanged. A later review begins its own bounded charged preparation segment and never authorizes training. A terminal operational receipt may close accounting before independent review; result status remains REVIEW_PENDING. This applies the already reviewed execution principle prospectively to preparation, not retroactively to v167.

## Acceptance evidence, before any launch

Use model-free tests in a successor only. Extend existing lifecycle/fault tests where possible rather than creating another research study:
- Reviewer unavailable/late and assistant disappears: local600s timeout closes without model calls; late response cannot launch or change closed debit.
- Success and cancellation: one owner, full startup/review/closeout charge, valid idle exemption only after durable commit.
- Missing/torn/late commit, permission failure, sleep/reboot and untracked child: UNKNOWN_UNCLOSED, no false close or refund.
- Concurrent/replayed approval, stale review/source/package, modified schema-authorized fields, wrong seed/count/ceiling: reject before worker creation.
- Current memory/storage/reserve failure: record operational failure, no extra fit/retry; exact old-science bytes preserved.
- Direct validator-to-controller handoff: no uncharged gap, no duplicate owner, all startup time charged. Need a bounded native local supervisor/Job smoke check with dummy workers before model use; pure mocks alone do not prove OS launch compatibility. Any such smoke check must be explicitly included in future implementation approval and use no model/data operations.

Future readiness must verify scientific equivalence and preserve artifacts, then obtain one independent delta review. Reuse the previously reviewed73-test evidence for unchanged dependencies; rerun relevant/full scoped pure suite after changes. Never run broad legacy project discovery that can train or read reserved data. No new market replay or generated-learning probes.

## Resource accounting and next approval

This design grants no resource extension. Charge its actual elapsed work and fixed closeout allowance under the existing237365.48980183917 ceiling; record final debit in design_closure.json. All past waiting remains charged exactly as reviewed.

A future implementation proposal must provide ONE adequately scoped envelope instead of repeated one-hour additions: use the prior reviewed planning basis64800seconds (10800implementation/preparation +54000reserved execution), from this design's final closed debit D. Proposed total ceiling D+64800; requested additional allocation=max(0,D+64800-current_ceiling). These are planning terms only, not a grant or completion guarantee. The10800 includes review waits, pure/native dummy tests, all short-segmentcloseouts and launch transfer. If consumed before reserve is met, stop; no automatic extension. A600+300segment costs at most900 only when closure succeeds; unresolved failures may exceed it and must retain actual debt.

At the instant of first fit, remaining>=54000; after charged launch preparation it must still satisfy the original10800*remaining_fits+21600 rule. Mere pre-transaction54000 is insufficient. All spending including launch/controller/verification imports is charged. Preserve4GiBuniquephysical artifacts including successor ledgers/review inboxes;6GiBpreworker physical/commit/disk,3GiBongoinghost and4GiBworker; initial1200secondcooling then18000active/1200cooling unchanged.

Future approval may authorize implementation plus a conditional single launch under the final independently reviewed validator/package, provided the human explicitly accepts that scope. Otherwise request launch approval once after CLOSED_READY. Do not infer implementation-only approval permits training. v167 approval cannot authorize a changed successor runner or higher ceiling.

## Outcome

PROCEED with this design as the recommended correction; implementation remains NOT_AUTHORIZED. No new scientific comparison. Next task is one version-local preparation-supervisor/binding implementation with adequate separately approved resource envelope and independent delta review, then the original comparison only if launch is explicitly authorized and all guards pass. If this minimal implementation cannot preserve scientific identities, ownership or accounting, REJECT launch. Historical v167 closure remains immutable.
