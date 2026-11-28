# Entry-surrogate transport implementation plan

> Agentic workers: execute inline with executing-plans; independent whole-result review at readiness closure.

Goal: implement v134 faithfully and complete only its authorized36 readiness passes, with no scientific fit.
Architecture: immutable copies of v132 core/evaluation/identity; successor-local entry buffer/actor subclass composes ContextPPO RNG handling; shared matrix/guards/controller handles readiness and later separately approved execution.
Tech: existing Python/PyTorch/SB3 recurrent stack, CPU only. Spec: ../version4.134_entry_transport_design/protocol.md.

Constraints:21600active seconds from budget_origin (240s conservative initial charge),2GiB physical including referenced baseline;512test optimizer calls/4096adapter transitions maximum; no production changes/market access. No automatic scientific unit retry. Registered fits remain unauthorized.

Isolation ruling: existing ordinary checkout; use the explicitly approved version-local research isolation rather than a new checkout that would lose untracked immutable inputs. No branch-wide edits or dependency installation. Existing exact source/runtime hashes are the relevant baseline, not unrelated full-project suites. User explicitly approved implementation/readiness, so proceed inline through this plan without a redundant plan-only approval. No automatic commits of existing user work.

Review focus: pre-action metadata vs auto-reset; cyclic recurrent mask flattening; dropout/RNG sequencing; serialized RMS identity; stale approval/accounting and orphan workers.

## 1. Guards and topology
- [x] Add failing stdlib tests for exact60matrix/36readiness/48replay topology, classification boundaries, stale authorization and budgets.
- [x] Implement safety.py/contract.py: ledger,test reservations,immutable baseline map, generated-only guard, physical storage, final-stop binding and separate fit permission.
- [x] Verify tests and copied source identities; preserve root predecessors.

## 2. Treatment and mechanical parity
- [x] Add failing mask/manual-gradient/metadata tests.
- [x] Copy v87 entry_policy locally and compose ContextPPO with its train/buffer in a treatment subclass; no other scientific diff. Keep ordinary model builder initialization identical.
- [x] Run <=512 charged disposable optimizer calls on artificial buffers: repeated all-eligible updates, dropout/state/Adam/RNG and sampled batches parity; partial/empty rows, KL stop, reset/padding and serialization. <=4096 generated adapter transitions; no learn() or abbreviated fit.

## 3. Controller and saved artifacts
- [x] Implement pairs.py and runner.py, inherited evaluation and exact source/runtime checks, controller/worker leases, unique artifact receipts, fit gate and readout. Baseline ordinary control pairs remain read-only with old contract; new pairs have treatment metadata and new contract.
- [x] Test guards/topology/readout classification using literal data; test unit failure and finalization without scientific optimization.
- [x] Bind sources then run exactly12references+12controlfinals+12treatmentinitials in fresh workers. Persist each once, validate exact original traces/ledgers/summaries (initial pair matches tensors/RMS/Adam). Do not run action replays or treatment finals now.

## 4. Readiness closure
- [x] Verify source/runtime/baseline identities,36passes, all12controlpairs+6newinitialpairs, resource forecast and usage ledger; save READY candidate.
- [x] Independent implementation/readiness review; resolve issues, pin/reverify affected artifacts without uncounted reruns.
- [x] Save final accounting stop AFTER review, then approval-binding proposal; preserve roots and stage manifest. Ask separate fit approval only if all guards pass. Otherwise record NOT_READY and exact remaining work.

Completion note: all implementation/readiness steps completed and independently reviewed. Scientific fits are not part of this completed authorization. Original36receipt contract retained through the explicit preserved-source mapping; see progress.md and final stop.
