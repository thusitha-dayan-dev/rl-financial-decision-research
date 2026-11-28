# Independent implementation readiness review

Decision: **APPROVED**, 2026-10-14, for the single registered six-cell batch using the exact pins below. The runner must still pass its guarded TRAIN identity checks, and the coordinator must inspect current processes immediately before starting once. This is not a market-result, profitability, confirmation-access or deployment approval.

Reviewer: independent `daily_ppo_review` agent. Scope includes core.py, runner.py, all three version-local test modules, the amended protocol and plan, prior design review, relevant native environment/normalizer/network/training source, pinned installed RecurrentPPO setup behavior, final synthetic smoke and source/runtime bindings. No market payload or saved market model was read by this review. Independent evaluation tests used synthetic frames and a mocked model loader; no additional fit was launched by the reviewer.

## Exact evidence

- pins.json SHA256 `1f9b4d445fa56d154755bf73f5b7c2acb13450b463a9011eb23e019953ef6f5d`
- protocol.md SHA256 `d4339c0d8163f0b572884e6de16921fe98efe5baad185509d08f51bbbb2dc75e`
- implementation_plan.md SHA256 `3e85243433075a12ff8c7480538440e4a2869474d38e63560b8301c23e20a61c`
- smoke_receipt.json SHA256 `0ebc2840248891094e838a3465562038962692972162c6e96782dc0024a90a2c`
- All 16 source/metadata/runtime-file pins matched actual bytes. The design receipt binding, smoke source hashes and installed runtime matched those pins.
- Independently reran all 17 tests: passed; evidence is reviewer_tests_final.log. Four reviewer-authored tests exercise post-load RNG reseeding and sampled repeatability, scripted ON/OFF economic identity, numerical/full-horizon gates, and legitimate adverse shortened traces.
- Final source-bound smoke receipt reports all six cells at 256 synthetic transitions each, 72 evaluation streams, deterministic reload checks plus sampled reload checks in smoke, and successful artifact-manifest verification. All smoke streams reached their declared horizon. Largest synthetic ledger discrepancy was $0.0005006790161132812, within its declared diagnostic allowance.

Runtime verified: Python 3.14.6, NumPy 2.5.1, pandas 3.0.5, PyTorch 2.9.0+cu129, SB3/contrib 2.9.0, CUDA 12.9, NVIDIA GeForce RTX 5070 Laptop GPU. The synthetic smoke uses CPU and reduced rollout/epoch settings; it proves lifecycle behavior, not long CUDA runtime performance or market learning.

## Findings and resolution

The evaluation RNG was initially seeded before RecurrentPPO.load, whose installed setup reapplies the stored model seed. The corrected code reseeds afterward, records the seed/digest, and passes independent repeatability/seed-identity tests. Initial policy tensors are now saved as well as hashed. Design validation now rejects stale protocol/plan hashes. Native float32 ledger discrepancies are retained with signed/absolute values and the preregistered conservative allowance; economic gates require margins exceeding the relevant allowances. Legitimate liquidation/insolvency now remains an adverse scored result, with full horizon required by the stronger candidate gate. No old failed gate was changed or promoted.

Mask routing, terminal handling, train partition construction, exogenous episode schedule, configured friction, normalizer persistence, paired initialization, completed-update checkpoint placement, final-only scoring and replay, data guards, no-overwrite directory ownership, finite budget, cooperative cooling and interrupted-run preservation are consistent with the registered design. End-of-run source and TRAIN digest rechecks reject completion if bytes changed. The duplicate protection is the exclusive run-directory creation plus its PID record; current-process inspection remains an explicit coordinator launch requirement, not an automatic claim made by this receipt.

HOLD is evaluated and asserted to have exactly zero net/no trades once per block/cost in the first cell. Its traces are not separately persisted. This is not a readiness blocker under the protocol's requirement to evaluate the reference; successful lifecycle completion covers the assertions. Do not claim that separate HOLD trace artifacts exist.

Unresolved blocking findings: **none**. No market outcome has been certified. Budget/cooling checks are cooperative and do not promise interruption of blocked OS/I/O or in-progress training operations. Native same-close, TP/barrier assumptions, consumed-development scoring, finite training budget and the non-proven numerical allowance retain their stated limitations. A completed batch still requires independent final review against exact pairs, source/data integrity, all streams and unchanged gates.
