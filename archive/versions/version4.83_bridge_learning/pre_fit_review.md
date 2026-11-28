# Independent pre-fit review

Reviewed 2026-10-08 before the registered fit. Verdict: ready to attempt the
registered reference gates and, only if all pass, the six bounded fits. No
remaining critical or important finding. This is a code/contract verdict, not
a claim that references or learning gates have passed.

Scope: `experiments/bridge_fixture.py`, `experiments/bridge_learning_gate.py`,
`tests/test_bridge_learning.py`, protocol and progress. Inspected the pinned
execution adapter, parent environment, learning recipe, normalization, budget,
source-pin chain, and preceding economic runner as dependencies. No production
source, market file, historical checkpoint, or other existing artifact was
modified. This review did not fit a policy or run a registered numeric study.

## Evidence and strengths

- Hidden classes are independent across blocks; null cues use separate draws
  with the registered marginal distribution. Raw OHLC, ATR and funding fields
  are removed from network features by the inherited environment. Other market
  inputs are the declared noise and clock fields; account state is causal.
- Entry eligibility depends on phase and inherited position/cooldown state,
  never truth. A correct cue can act at phase zero and fill at the next open.
  The phase-four bar exercises inherited protective exits; no forced exit is
  introduced. NONE is permitted to request an entry and has stop-loss risk.
- Episode generation has its own root-seed/episode-number schedule. Signal/null
  paths consume the same exogenous draws independently of actions, and training
  path digests are compared across arms. True termination is 256 transitions.
- Six fresh flat policies, seeds 42/43/44, exactly 65,536 steps per fit, four
  training environments, inherited 128-LSTM/128-128 MLP PPO parameters, zero
  and final evaluations, and all-seed/null gates match the registered recipe.
  Eight evaluation environments over 1,024 steps give 32 complete episodes.
- Evaluation freezes copied RMS state, restores RNG and policy mode, and uses
  a separate sampling RNG. Final reload checks compare scores and every saved
  array. Forty-two saved streams receive fresh action replay and ledger checks.
- Active-budget boundaries cover reference evaluation, training steps,
  optimizer work, saved-model reload, replay, and final artifact hashing.
  Existing output is rejected rather than overwritten or silently resumed.
- `python -m unittest tests.test_bridge_learning -v`: 7 tests passed in
  11.406 seconds. These covered path independence, phase gating, funding and
  protective-exit timing, ledger/action tampering, gate completeness, evaluation
  state preservation, fresh test-model reload, and generated parquet reads.

## Findings

Resolved during review: the first runner revision omitted the promised initial
policy-weight fingerprint. The reviewed revision captures
`state_digest(model.policy.state_dict())` before zero evaluation, compares it
between signal/null cells with the same seed, and persists
`initial_policy_sha256` in the cell result.

Minor evidence-hardening note: the saved-ledger loop recomputes `summarize(data)`
but discards its returned metrics; the lightweight `verify()` checks artifact
hashes and gate arithmetic without deriving every saved JSON score from its
ledger. The registered independent saved-ledger verification should explicitly
compare references/zero/final JSON economic fields with ledger-derived values,
then recompute the final gate. This does not block fitting because scores and
arrays currently originate in the same evaluation and the required independent
verification remains outstanding. Causal replay uses the same environment
implementation and must not be described as an independent economic model.

Scope wording: “own generated file” applies to parquet market-input reads.
The pin chain also reads historical artifact bytes to verify fingerprints;
it does not deserialize those historical models into these fresh policies.
The coordinator confirmed this interpretation and will clarify documentation.

## Declined to judge

- Real-market edge or a causal BTC entry rule: explicitly outside this known-cue
  synthetic control.
- Same-close versus next-open causal effect: there is no matched clock contrast
  in this study, and the protocol disclaims that interpretation.
- Complete live-state parity: finite horizon and synthetic opportunity clock
  are explicitly retained limitations.
- Actual reference performance and learned outcome: reserved for the registered
  run; this reviewer did not execute extra evaluation streams.
- Independent post-run numeric conclusions: no saved study exists at this
  review point. Any such verification must stay within the total 7,200-second
  active-work cap, not receive an automatic extension.

## Reviewed source fingerprints

SHA-256 at review completion (later edits require checking the affected scope):

| File | SHA-256 |
| --- | --- |
| experiments/bridge_fixture.py | f0f6ef0b7c51a5e0fac2adcddf593d826f9c6a7cd25e750350e04c1f1be29770 |
| experiments/bridge_learning_gate.py | 9095b8139add68e73b9512bcc3eefc0bca5204d1ff9b01c4b63edb372cfb4af6 |
| tests/test_bridge_learning.py | 71231328082d83c6734b47166159ed328eb7b44157138470e87db309b66b2d42 |
| versions/version4.83_bridge_learning/protocol.md | a0aea275346c573f50fbca96af6f42dae6dff5415014059935eb60f6a13aae2e |
