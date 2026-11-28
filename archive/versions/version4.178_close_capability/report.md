# v178 CLOSE capability implementation â€” pending independent review

Implemented one isolated 81-field RiskEnv/FrameEnv adapter with native three-action geometry. OFF continues while occupied; ON closes an occupied opposite request inside the native step after the reward denominator is captured. Flat entries, native protection, funding, cooldown, reward and v176 gap-correction methods remain shared. The capability flag cannot be changed through normal attribute assignment after construction.

## Observed verification
- Native continuation RED test failed as expected, then passed after the capability branch.
- suite1:18 tests,3 failures,0 errors. These exposed test fixture assumptions: native float32 fill rounding versus exact-real decimals; VecNormalize's float32 reward return; the77-field comparison mistakenly used configured4bps rather than explicit matched5bps research fees. Candidate economics were not changed to satisfy these tests. The exact failed test source is preserved in history/suite1_test_close.py with matching receipt hash.
- suite2:18/18 passed. suite3:21/21 passed, including additional false-gap, sampling-cutoff close, generated hardclip transform identity and per-trace arm/config/schema/source identity.
- Final cumulative usage2594/4096 transitions,302/512 settlement attempts, including RED/failures and independent rerun. No historical budget was reset. The unused allocation is not permission for additional experiments.
- Exact OFF/reference parity covers both directions, friction1/2, stops/gaps, funding and termination. Separate explicit ON/OFF no-treatment runtime parity covers both directions on quiet base-friction paths through termination, plus disposable-normalizer checks. Shared no-treatment source logic is additionally supported by the AST check; do not inflate that into a wider runtime matrix. Literal long/short cash/fees/funding/log rewards use independent real arithmetic with explicit float32 forward-rounding bounds. Same-path parity remains exact.
- Verified first-next-candle stop cannot be rescued; ages0/1/47/48/49; cooldown t+47/t+48; no reversal/reentry/double settlement; future-payload independence of immediate fill; normal ordinary-gap multiplier without stop surcharge; reset/sampling/data-end/data-gap/liquidation handling; field order, zero risk fields, disposable market-only RMS and frozen evaluation behavior; reset-schedule/RNG identity.
- AST comparison removes only the capability branch and named metadata additions and then exactly matches pinned native step AST. v176 settlement methods are reused by function identity, not copied into77-field observation ancestry.

## Scope and limits
All candles/features/funding are generated in memory (year2000). Only JSON schema/provenance metadata and pinned source are read. An audit hook denies project payload reads; construction supplies an in-memory frame. Disposable transform and normalizer checks use generated values only. Actual learned transform/model integration remains untested and unauthorized. No model load, inference, optimizer step, historical market replay or production modification. Imports load library code including Torch/SB3, not fitted models. An upstream Gym deprecation notice appears during import; no runtime error follows it.

Age0 and ordinary-gap multiplier cases include explicitly constructed generated occupied states; they are not claimed reachable policy episodes. No market benefit, learnability, primary loss-cause identification or training readiness follows from a mechanical pass. v174 NO_CONSISTENT_FRONTEND_IMPROVEMENT and all earlier negative gates stand.

## Independent review and conclusion
Independent reviewer PASSED21/21 in one counted rerun; saved traces match suite3 exactly. Its separate saved-array arithmetic verification confirms651 successful rows plus3 rejected/charged attempts,24 discretionary closes and4 literal funded long/short friction1/2 cases. It verified26 frozen inputs,10 source/schema pins and29 predecessor entries. No critical/important findings. One wording qualification about parity coverage was corrected above without modifying code or rerunning experiments. Original reviewed report/progress bytes are preserved in publication/baseline_mapping.json.

[Independent receipt](independent_review/review.json) | [Full review and scope exclusions](independent_review/review.md) | [Saved verification](independent_review/saved_verification.json)

The matched CLOSE adapter is mechanically ready within generated scope. It is not training-ready, market-ready or production-ready. The next proposed work is one design-only decision on a matched CLOSE learnability comparison with causal/null/reference controls; reject it if it cannot distinguish learned useful close decisions from trivial closing/exposure changes. Separate approval is required. No new training command is appropriate now.

