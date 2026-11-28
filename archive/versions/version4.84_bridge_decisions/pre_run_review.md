# Independent frozen-diagnostic pre-run review

Reviewed 2026-10-08. Verdict: ready to attempt the single registered 24-stream
diagnostic. No remaining blocking correctness finding. This receipt does not
claim a completed study or independently verified numerical result.

Scope: bridge_decisions.py, test_bridge_decisions.py, v4.84 protocol, pinned
bridge_learning_gate.py, bridge_fixture.py, and selective_normalization.py.
No implementation, parent pinned file, or evidence artifact was edited by this
reviewer. No registered evaluation or fit was started by this reviewer.

The zero policy uses the identical original constructor, seed, policy recipe,
and untouched newly constructed RMS. Its initial weight digest must equal the
original saved digest. Both deterministic ledgers and normalized observation
hashes must exactly reproduce the original zero/final evidence. Final policies
load their own saved model/normalizer pair, whose bytes are in the verified
parent manifest chain. No optimizer method or fit is invoked.

All streams use the deterministic parent root (83,100,000 + seed*100), with
separate sampling RNG root+7919. The LSTM state begins at zero, propagates on
every observation, and receives true episode starts every 256 steps. Existing
ledger validation checks the saved starts schedule. Sampling uses the same
registered cumulative-probability convention as the parent; saved probability
vectors must be finite, in range, sum to one, and reproduce every action.
Raw generated visible cues are checked against the feature slice before
inference. Hidden classes are recorded for analysis and never drive actions.

The block subtraction correctly treats four blocks inside each 256-step
episode independently and reconciles all 128 block outcomes with 32 episode
totals. The fixture closes entries at the protective phase-four bar, so block
ends are flat. Existing economic, reward, entry, settlement, and drawdown
identities are retained. Source and parent-artifact fingerprints are checked
before and after the run, and existing output is rejected. Policy/RMS hashes
are checked around evaluation; policy mode and global RNG are restored.

Independent focused validation: `python -m unittest tests.test_bridge_decisions
-v` passed all 4 tests in 11.854 seconds. This includes an unregistered seed-7
fresh policy integration fixture, exact original deterministic ledger and
observation equality, matched sampled paths, changed sampled actions, and
policy-state preservation. This was test execution, not the registered study.

Completion obligations agreed with coordinator:

- The independent numeric helper must add its elapsed time to the registered
  run_receipt active time and reject completion at/above 1,800 seconds. The
  runner alone does not account for later independent review time.
- Independently recompute all recorded summaries and exact deterministic parent
  arrays, and derive missed/wrong/NONE probability mass and per-class entropy
  from the saved vectors. Current main summaries retain class mean vectors and
  aggregate entropy; supplementary fields can reside in the review receipt.
- Validate row uniqueness, expected files, roots, per-episode path constancy,
  matched paths, and parent observation-hash agreement independently. Main
  verify is a useful integrity check, not an independent numerical derivation.

Interpretation limits: same exogenous paths do not preserve account/recurrent
histories after divergent actions. Observed block outcomes are selected-action
outcomes, not counterfactual returns; action groups have endogenous account
sizes. Null visible-cue agreement is not hidden-class prediction. Results cannot
attribute failure causally to entropy, establish a promotion gate, or establish
market profitability. No temperature/seed/checkpoint selection is authorized.
Independent numeric review will not deserialize models, call inference, replay
environments, or reconstruct normalized observations; its observation assurance
is saved-hash comparison plus reviewed runner checks.

Reviewed SHA-256 fingerprints (later changes require affected-scope review):

| File | SHA-256 |
| --- | --- |
| experiments/bridge_decisions.py | d31560c6cf9fbd988f28d8bb296e4097a0d55b545a6a20377329a1495f8320ed |
| tests/test_bridge_decisions.py | d6c3cec9a5ba26c563ea9c906e9b85941eb7b8ccc1f2ff917543a87da21fbd9d |
| versions/version4.84_bridge_decisions/protocol.md | c8730294d26d82d1543eb10124deb700f61dddb6110eba5ff75fd0727419f022 |
| experiments/bridge_learning_gate.py | 9095b8139add68e73b9512bcc3eefc0bca5204d1ff9b01c4b63edb372cfb4af6 |
| experiments/bridge_fixture.py | f0f6ef0b7c51a5e0fac2adcddf593d826f9c6a7cd25e750350e04c1f1be29770 |
