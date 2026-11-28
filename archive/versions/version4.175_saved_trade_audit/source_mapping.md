# v175 source mapping and recoverability

The saved fields support literal exit-age/reason and pre-action eligibility descriptions. They **cannot identify actual false-gap equality events or actual trailing-stop tightening**. The known equality surcharge remains in the pinned inherited source, which justifies a separate correctness decision but does not identify the primary profitability cause.

This supporting audit read the continuity instructions, current decision/ledger, approval, registry and prior evidence. It inspected source and metadata, plus NPY headers and first-trade keys for one simple stream (v174/003) and one retained custom stream (v141/006). It did not parse their full ledgers or array payloads, execute environment/model code, access market data, or analyze current-stream outcomes. Full per-stream validation belongs to the parent audit.

## Source identity and active contract

The active chain is v174 `EntryEnv` -> v121 `RiskEnv` -> v113 `FrameEnv` -> root `CryptoTradingEnv`. The inspected root environment/config, inherited cores, adapters and evaluators match their applicable v174 pins. The shared inspected sources also match v141 pins. v174/v141 adapters are byte-identical; the only evaluator text difference is v174's family validation call. Exact SHA256 identities, inspected subsets and schema samples are in [source_mapping.json](source_mapping.json); this is not an exhaustive runtime/manifest verification.

Root `trading_env.py` SHA256 is `70bbd5c402f760e41a3d87a0adce861441d321d8e7678aacc6a825c895151d95`. v174 `adapter.py` SHA256 is `8a11a57c5dff9ac7dc4b264d62bb1bbe342f89fa860a6518aa7159d26577f491`.

The current contract is one position, leverage 3, 8% equity margin, SL/TP multipliers 1.5/3 of `max(ATR, 0.5% price)`, 48-bar trailing freeze and 48-bar post-exit cooldown, zero partial fills and signed historical funding. v113 core:36-41 overrides fees to maker 2/taker 5 bps; stress doubles spread/slippage, not fees/funding. Root defaults are not these research fees. Risk OFF adds four literal-zero observation slots (v121 risk_core:59-73), and the evaluator saves no observations or internal stop state.

## Exact order and age boundaries

At close t, v174 adapter:10-29 records eligibility before the requested action. Root trading_env:873-883 may open at that same close; then 889-893 advances to t+1, checks exits and applies historical funding to survivors. Stops use previously active levels once (684-775). At the reached open, inclusive SL comparisons take priority over TP comparisons. If no opening exit occurs, both intrabar barriers use proximity to open, with an equal-distance tie selecting SL. OHLC does not reveal actual first touch.

After surviving those exits, the position updates extrema. At age 48 or later it may tighten the stop; the new level is active only on the next candle (759-771). Thus protection can exit at age 1; exits through age 48 cannot be caused by a newly trailed stop; age 49 is the first possible exit using a trailing update. Age above 48 establishes prior update eligibility, not actual tightening or a binding trailed level. There is no configured maximum hold. Historical funding follows intrabar exits; liquidation and true-end settlement follow funding (895-919). Sampling truncation retains holdings.

An exit at e sets `last_exit_step=e` (524). Decisions e through e+47 are cooldown-blocked; e+48 is the first permissible re-entry, subject to other guards. A position exiting on reached candle e does so before the next decision at close e.

## Saved-field meaning

The schema samples agree: 17 trade keys and nine trace arrays. Source is trading_env:530-548 and v174 evaluation:23-41,46-63.

| Saved fields | Meaning and limit |
|---|---|
| Trade `entry_step`, `step`, `holding_duration`, `reason`, `direction` | Local entry/exit candle indices, their difference, closure label, and long/short direction. Exit age/reason is directly recoverable. |
| `entry_price`, `exit_price`, `quantity`, `position_size`, `leverage`, `trade_id` | Adjusted fills, crypto units, actual equity-margin fraction, leverage and closure-order identifier. They contain no raw price/barrier path. |
| `gross_pnl`, `fees`, `funding`, `pnl` | Executed-price gross minus fees minus signed funding equals net. Gross already includes crossing friction and is not frictionless PnL. |
| `slippage`, `exit_slippage_per_unit` | Entry-plus-exit slip cost and final exit slip per unit. Slippage is already embedded in fills; subtracting it again double-counts. Spread is not separately saved. |
| Trace `actions`, `reason`, `opened`, `steps`, `probabilities` | Pre-action requests/eligibility at t, actual entry at close t, local t and action probabilities. Probabilities are not calibrated market-outcome probabilities. |
| Trace `equity`, `balance`, `funding` | N+1 states: initial account then post-transition marked equity, free cash and cumulative signed funding. |
| Trace `rewards` | N transition rewards. Evaluation disables reward normalization; its literal verifier checks reward/equity identities. |

Reason codes are **0 eligible, 1 occupied, 2 cooldown, 3 capital**, with occupied checked first, then cooldown, then capital (adapter:9-18). These are exclusive labels, not separately logged overlapping masks. Cross-tabulating nonzero reason with a LONG/SHORT request describes blocked requests; it does not identify missed profitable trades. A HOLD in an eligible state is different from a restriction. The single-position guard makes the age/DCA checks redundant for opening a second position; requests do not reverse or explicitly close the held position.

Under this contract, capital code 3 is structurally unreachable on valid finite positive flat states: without a position, equity equals balance (trading_env:439-470); required cash is `equity * .08 * (1 + 3*.0005 + .02) = .08172 * equity` (581-585). This is a source deduction, not an observed count. Any code 3 occurrence requires a consistency investigation. Pre-action position age can be reconstructed from a complete ledger for `entry_step < t < exit_step`; this is not exact intrabar holding time.

## False-gap defect and missing information

Root trading_env:703-715 labels an opening price at/beyond the active SL as `gap_sl`, including equality. A trailing update may set SL exactly to prior close (763-771). Closing any `gap_sl` multiplies slip by 1.5 solely for the label (498-502), separately from the discontinuity-greater-than-ATR multiplier (399-404). The equality case `SL == prior close == next open` therefore has the known surcharge despite no opening discontinuity. v156 environment_review:29-37 already documented and historically reproduced this mechanism; no new reproduction was run here, and its old v4.7 amount/count is not a current-policy estimate.

Neither saved artifact contains active SL at exit, initial SL, prior raw close, next raw open, ATR history, extrema or trailing-change flags. Adjusted fills and account traces do not uniquely identify those omitted inputs. Consequently gap_sl counts cannot be renamed false-gap counts; actual affected-event count, false-gap cost, MFE/MAE, and actual trailing tightening/binding remain unavailable.

A purely algebraic component is available if useful: for a recorded gap_sl, the final 1.5 label multiplier contributes `exit_slippage_per_unit * quantity / 3` to its recorded crossing cost. This includes legitimate gaps and is **not** an identified false-gap amount, full net benefit or corrected-policy return. Changed fills affect fees, cash, later sizing/eligibility and recurrent trajectories; no counterfactual profitability follows from adding any component back.

## Novelty and recommendation

v17 report:3-38 already answered frozen ridge/tree cost-removal, cap48 and no-trailing sensitivities; those are not PPO retraining results or attainable cost-free returns. v156 environment_review:80-82 records the later v75 independent closure; its scoped exclusions do not reopen the completed review. v81 README:17-33 already established the timing and guard boundaries with generated cases, not current PPO trajectory frequencies. v156 already established the surcharge mechanism and simulator limits. v171 conditional plan:35-45 specifically left the new PPO exit/restriction descriptions open and required missing fields to remain unavailable.

The genuinely new v175 evidence is the descriptive audit of completed matched PPO trajectories. These source checks delimit that analysis; they do not repeat entropy, reward, optimizer or risk studies. A separate, versioned **false-gap correctness contract and bounded regression repair is justified** if the parent audit selects it. The present evidence does **not** justify identifying it, TP/SL, trailing freeze or cooldown as the primary loss cause, selecting new parameter settings, or automatically launching another fit. No economic change should be inserted into only one retained comparator arm. Parent quantitative/final independent review remains separate from this completed supporting source task.
