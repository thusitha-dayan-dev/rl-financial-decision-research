# Completed design assessment

17 November 2026. Decision: proceed to implementation/readiness of the bounded eligible-WAIT coverage diagnostic in [protocol.md](protocol.md). Do not launch a new RL model or generic all-state net regressor. Protocol design and saved-trace inventory are complete; outcome execution is unstarted.

| Original evidence inspected | What it already answers | Effect on this design |
|---|---|---|
| [Joint-feature screen](../joint_cash_screen/report.md), completion receipt and current ledger | Fixed 60-feature additive predictor fails 11/12 later economics cells | No alpha/threshold retry |
| [Decision-value final ledger](../../../../decision_value_design/progress.md), original assessment/protocol and saved verification | Fixed-hour policy-independent entry/WAIT universe and direct economics objectives already tested; all selected rules WAIT | Correct the overly broad suggestion that adding WAIT/net labels alone is new |
| [CLOSE screen](../../../../close_exit_screen/report.md) | Small exit predictor worsens full-trade economics | No exit-age/depth sweep |
| [Prior-day pattern](../../../../btc_range_reentry/report.md) and its original protocol | One concrete pattern loses even at eligible PPO WAIT states | No assertion that waiting means missing an edge |
| [Reopening assessment](../../../../post_gamma_priorities/reopening_assessment.md) | Multiple earlier direct-net/calibration/recency/information leads retain failed or unconfirmed gates | Require a specific mechanism before another profit-directed fit |
| Current DQN wait_audit branch code and pinned delayed-wrapper/trace schema | Prior outcome sample conditions on executed entries; request precedes fill | Exact eligibility census and timing are feasible without fitting |

New evidence: [inventory.csv](inventory.csv) records 134,959 eligible memberships, including 132,412 WAIT and the exact 2,547 entries from the earlier screen. Entry coverage is approximately 1.89% of this eligible population. Seeds 43/44 contribute many more WAIT memberships than seed 42; do not pool them into independent market evidence. Outcome usefulness on the excluded population remains unknown. A full outcome census would cost up to 25,912,128 branch steps, so the protocol freezes at most 32 WAIT samples per mandate and preserves population weights.

Verification: internal saved-hash, request/due, eligibility, opened-action and horizon checks passed; no native replay or independent review claimed. Initial inventory attempt found a prior-manifest coverage gap for zero-entry mandates and stopped before producing outputs. The revised census distinguishes newly pinned traces from those with an existing feature-screen hash; full native parity is still required. No old hash was replaced or mismatch ignored.

Actual process inspection found no Python workers at assessment time; this is not a permanent runtime assertion. No new training/background worker was launched. No market price arrays or new branch outcomes were opened/generated. The inventory reads only saved action/execution arrays; archived NPZ bytes were hashed for identity.

Remaining uncertainty: population-selection limits of the recent DQN diagnostics, then whether a separately justified causal signal can survive sequential economics. Independent review remains pending before promotion; prior missing reviews are not retroactively passed. The next concrete work is implementation and the protocol's readiness checks, not an unreviewed training launch.
