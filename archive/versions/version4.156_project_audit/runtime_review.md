# Runtime, integrity and research-continuity audit

Scope: read source and saved receipts; two isolated mocked-function reproductions, nine synthetic-file access tests, and syntax parsing. No worker duplication, market payload, model forward, optimizer step or source repair was performed by this audit. The already authorized v155 no-step initialization completed independently while this review ran. Parent findings below require independent review of their stated scope; scientific readiness remains separate.

## Confirmed implementation findings

### RT1 — P2: unfinished cooling can exclude an unbounded interval from whole-task accounting

`../version4.155_market_frontend_readiness/safety.py:57` substitutes current monotonic time for the missing end of a cooling record. An abandoned cooling record therefore excludes all subsequent elapsed time. `runtime_probes.py` calls the actual Budget.state with mocked clocks: after 1,200 seconds and after 100,000 seconds, charged active time is identically 20,010 seconds. This conflicts with the conservative interrupted-session accounting requirement if unrelated implementation/review work continues while the record is open or recovery later accepts that entire interval as cooling.

This is a bookkeeping/failure-recovery defect, not evidence of PPO or reward failure. Existing `boundary()` rejects interrupted cooling before launching a worker; no duplicate fit or cap overrun is demonstrated. In the actual resumed interval, `cooling.json` recorded 1,200.0008646 seconds and initialization started only afterward. Preserve that actual record. A repair must bind pauses to an owner/epoch, cap provisional exclusion or fail closed on abandoned records, and reconcile any actual uncharged work prospectively without deleting debt. Do not infer that every minute of machine downtime is active compute.

### RT2 — P2: process discovery misses relative script paths and cooling controllers

`../version4.155_market_frontend_readiness/lifecycle.py:27` requires the complete absolute version directory in the command string and one of a short list of worker substrings. Pure mocked calls demonstrate that an absolute `test_initialization.py` worker is detected, the equivalent project-relative invocation is missed, and an absolute `lifecycle.py mechanical initialization` cooling controller is missed. `continue_cooling.py` is likewise not among the recognized entries.

Exclusive destination creation/claim prevents two workers from successfully owning the same unit; this audit does not show duplicate fitting. The gap matters before claims: two controllers could race on shared cooling/accounting. Normalize executable/script paths against process cwd, recognize all controllers, and use an exclusive owner record with PID creation time before mutating shared accounting. Permission-denied process inspection must not silently imply verified absence.

Both findings are reproduced in [runtime_probe_results.json](runtime_probe_results.json). The script imported only safety/lifecycle and mocked process enumeration/clocks. It did not change live session, cooling, quotas or launch any process.

## Reproducibility and governance limitations

- **P2 — reviewed local work is not fully represented by Git.** Of 583 inventoried Python files, 259 are not Git-tracked, all under recent v1xx version directories. `.gitignore:32` ignores JSON, including protocol pins, approvals and result receipts unless explicitly force-added. Root has no requirements/pyproject/environment lock manifest. Version-specific package/source pins substantially improve local evidence integrity, but a plain clone cannot reproduce this local research state. This is not proof that no external backup exists. Preserve an explicit backup/export manifest including ignored artifacts before any cleanup or migration; do not bulk-add model/data blobs without a storage plan. See `repository_reproducibility.json`.
- **Documentation is temporarily stale after runtime completion.** Root status still said no model worker had launched after the already approved initialization finished. The audit closure must replace that current-state text, retain exact prior bytes in `baseline_mapping.json`, and keep historical reports unchanged.
- **Accounting overhead is not science evidence.** v155 carries more than 31,000 seconds, mostly implementation/review/interruption accounting, while its first initialization uses zero transitions/Adam. v152 similarly reports 44,720.927 whole-task seconds at computation completion versus 1,450.085 cumulative scientific seconds. These ledgers are intentionally conservative, not GPU utilization or evidence that PPO received more learning. Avoid using elapsed research time or version count as proof of convergence.
- **Missing final readiness is a real blocker.** v155 still lacks complete family-aware pairs, generated integration, full runner/readout, final pins and independent readiness/stop. A passing no-step initialization and pure tests do not make it launch-ready. Broad user autonomy removes repeated human confirmation, not these guards or the fixed resource allocation.

## What verified in this audit

- Source/document inventory: 1,422 entries across experiments, tests, versions and root Python files; 583 Python files parsed without syntax error. This is syntax coverage, not behavioral test coverage or line-by-line certification.
- Existing `test_research_access.py`: nine tests pass with synthetic temporary files/mocked readers, including reserved/unknown paths, hardlink aliases, invalid registry and evaluator gate-before-reader. No real reserved data was opened.
- Nine key prior review receipts were inspected. Forty-two bound text/JSON/source identities from v142/v154 match current bytes; this is not a repeat of all prior binary/array reviews. Other reviews remain complete within their recorded historical scopes, not newly reverified in full here.
- Current no-step initialization: `../version4.155_market_frontend_readiness/initialization_receipt.json` reports seeds 42/43/44 with exact native initial tensors, common tensors, prelearn RNG preservation/restoration, fresh historical RMS and zero reset ordinals. `mechanical/initialization/completion.json` records exit 0 and ~8.31 active seconds. These are guarded runtime/mechanical assertions, not independently replayed model checks or evidence of market performance.

## Disposition

Fix RT1/RT2 in version-local readiness infrastructure with targeted regression/failure tests before any market launch. Do not alter pinned scientific sources, reset old budgets, rerun completed units or start an extra comparison merely to investigate them. The verified scientific question remains the reviewed v154 frontend-package contrast, conditional on completing all readiness gates and sufficient remaining allocation.
