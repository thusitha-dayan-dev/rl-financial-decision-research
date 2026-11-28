# Market frontend readiness implementation plan

> Execute inline with executing-plans and test-driven-development. The approved scientific authority is ../version4.154_market_frontend_design/protocol.md; no scientific redesign or market launch is authorized.

Goal: implement a version-local comparison runner and establish retained-control matching before any market fit.

Architecture: retain exact inherited adapter, EntryActorPPO, evaluation arithmetic and telemetry; add Padding initialization and family-aware pair validation. New accounting/authorization and a fixed 48-job queue surround these components. Retained outputs remain references, not writable hardlinks.

Constraints: 86,400 active seconds including implementation/review; 7,200 per future fit; 21,600 reserve; at least 43,200 at first fit; 4 GiB unique artifacts; 4,096 generated transitions / 512 disposable Adam calls cumulative. No market inference, training, reserved outcomes, collector or production changes. Final launch remains separately authorized.

1. Accounting and fixed contracts: test job counts, gate equivalence, debt/quotas, launch bindings and immutable ancestry. RED then GREEN. Write safety.py/contract.py/provenance.py.
2. Matching feasibility first: generated no-step env, all three historical initial tensor digests, original constructor/save/callback pre-learn RNG, env ordinal/RMS/action seed snapshots. Write test_initialization.py before frontend.py/model.py/pairs.py. If historical reconstruction fails, preserve proof and stop NOT_READY rather than build an invalid runner.
3. Generated integration: family/alias/optimizer membership, pair roundtrip and wrong-family/schema/tensor/RMS rejection; native ordinary PPO parity with recurrent resets/splits; bounded transitions/Adam recorded before operations. Inherit previous evidence for unchanged behavior rather than repeat full economics training.
4. Controller/evaluation/readout: exactly three fresh simple fits then 36 unique evaluations and nine repeats, with old 51 receipts; fresh subprocesses; fail closed on approval, integrity, memory, storage, worker death and budget. No actual launch in this task.
5. Independent readiness review; resolve blockers with targeted tests; pin exact sources/runtime/data and receipts; final accounting stop only after review; coherent roots and ledger. Report READY or NOT_READY honestly and request separate bound market approval only if ready.

Interfaces: safety supplies exclusive/atomic JSON, quota and budget checks to all inherited modules. The model wrapper exports the original API but adds initialization receipts. Pair validation preserves arm=False (ordinary actor) and adds frontend family identity. Contract maps simple/custom to the unchanged original relative/absolute gate. Controller consumes exact review/pins/stop/budget identities.

Review focus: importing old modules must not redirect writes to predecessors; full-weight identity is not RNG proof; initial common tensors do not imply later equal trajectories; retained artifacts are read-only; generated counters include failures; failed mechanical probes cannot silently be rerun; final stop must not freeze an open charging interval or authorize market work by itself.

Workspace ruling: use the explicitly approved version-local directory in the existing codex/research-recovery checkout. Historical artifacts and source contracts include untracked current-checkout paths; moving them or creating an empty checkout would not reproduce the approved environment. Preserve every predecessor and root baseline, use no production edits, and do not install/upgrade dependencies. User scope supersedes generic worktree/commit scaffolding. Persistent version ledger replaces disposable skill scratch.
