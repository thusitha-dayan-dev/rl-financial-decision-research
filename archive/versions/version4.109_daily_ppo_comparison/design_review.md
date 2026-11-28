# Independent design review

Decision: **APPROVED FOR IMPLEMENTATION**, 2026-10-14. This is design approval only; implementation readiness, synthetic verification, source/runtime pinning, current process inspection and final-result review remain required before their respective stages. No market fit is authorized by this receipt alone.

Reviewer: independent `daily_ppo_review` agent, dispatched by the coordinator. Reviewed exact bytes:

- protocol.md SHA256 `d4339c0d8163f0b572884e6de16921fe98efe5baad185509d08f51bbbb2dc75e`
- implementation_plan.md SHA256 `3e85243433075a12ff8c7480538440e4a2869474d38e63560b8301c23e20a61c`

Scope: AGENTS.md, current root status, v4.108 ledger and conclusions, v4.107 hypothesis/embedded ledger, default data registry, v4.109 protocol/plan, and relevant source in trading_env.py, selective_normalization.py, custom_networks.py, config.py, train_agent.py and research_access.py. No market payload, checkpoint/model load, network request or fit was performed. No runtime-state claim is made by this review.

## Design assessment

The new uncertainty is whether retraining with the fifteen daily channels removed improves this bounded existing recurrent PPO recipe. v4.108 already established current TRAIN clipping and distinguished legacy gaps; this study neither repeats that audit nor isolates clipping as the causal mechanism. Prior sensitivity and standalone rule evidence do not answer the retrained paired question. Previous failed gates remain failed.

Same-width masking after MarketVecNormalize preserves the parameterization, time/account routing and all hourly/four-hour inputs. Terminal masking is correctly required. Each arm's own train-only running statistics and any resulting trajectory differences are consequences of the intervention, not an additional normalization redesign. The protocol acknowledges cross-channel LayerNorm changes, short training horizon, descriptive rather than inferential gates, and the consumed-development status of scoring outcomes.

Chronological blocks, flat independent score starts, final settlement, recurrent resets, fixed evaluation seeds, final-only endpoint selection and exact reload replay support an interpretable engineering comparison. The 192-row gaps are a declared separation, not a claim of statistically independent windows or a purge of all backward-looking feature history. Exogenous episode seeds separate the reset schedule from trading RNG; early termination can still alter wallstep exposure and is explicitly reportable.

Native same-close execution, optimistic TP/barrier assumptions, fixed native risk/account state and shared 2/5 bps fees are stated explicitly. This is not the v4.82 next-open adapter and is not a direct replay of the older 1/4 bps production-cost run. Stress crossing changes spread/slippage while preserving fees. Three paired seeds, exact transition count, order, active-time/artifact limits and cooling define a bounded experiment without automatic expansion.

The improvement and stronger development gates are conservative descriptive screens. Net profitability cannot be inferred from a relative improvement alone; even the stronger result requires a new confirmation design. Neither access to reserved data nor deployment follows from this design.

## Findings resolved before approval

1. Training normalization settings were unspecified: revised protocol now explicitly pins norm_obs/norm_reward, observation/reward clipping, gamma and epsilon.
2. The phrase "zero initialization weights" could imply changing the initialization scheme: revised protocol explicitly uses timestep-zero seeded initialized weights and reserves zeroing for OFF observation channels.
3. Scoring seeds, initial capital, pooled net and drawdown arithmetic were insufficiently exact: revised protocol now specifies the seed formula, initial 10000, settled net, independent-block sum and peak-based fractional drawdown including initial equity.

Unresolved design blockers: **none**.

## Required implementation verification

These are pending implementation checks, not completed tests or new design blockers:

- Verify exact manifest feature order and fifteen daily indices, account/time routing, reset/step/terminal masks, and scripted-action raw reward/execution identity.
- Verify paired timestep-zero model state equality, not only seed labels or saved artifacts.
- Account for CryptoTradingEnv's constructor reset without silently consuming an episode ordinal. Confirm fixed schedules and both ordinary cutoffs and early termination reporting.
- Supply only the intended frame slice to environment construction. For each half-open score block, execute len(block)-1 transitions and settle on its final included row; training must never obtain score rows through constructor/session boundaries.
- Set stress friction without silently changing maker fees: native set_friction resets maker_fee to taker_fee*0.25 and cannot be used uncorrected for 2/5 bps.
- Reconcile settled equity to trade net PnL and funding/cost records. Native trade gross_pnl already embeds crossing effects, and native summaries lack a separate spread field; do not present this as a complete gross-market-return decomposition without additional verified accounting.
- Implement precise disposition precedence with the registered gates unchanged; report all streams even on support failure.
- Prove lifecycle, completed-update paired checkpoints, interrupted-stage preservation, no automatic non-bitwise resume, budget/cooling/overwrite controls, guarded access and current process/PID-lock checks. Bind readiness to exact source/runtime/data metadata/protocol/registry bytes.

An independent implementation review remains pending. This scoped design review need not be reopened merely because those explicitly excluded implementation tests are pending; a protocol or plan byte change requires revalidation of this hash-bound approval.

## Premarket numerical and scoring amendment

The protocol hash above was revalidated after the coordinator added numerical and scoring clarifications. The exact original review bytes are preserved at baseline/pre_numerical_amendment_design_review.md and .json; the JSON records that predecessor mapping.

The amended design remains **APPROVED FOR IMPLEMENTATION**. The native float32 accounting path is retained equally across arms. B = .005 * (1 + 2 * closed trades + nonzero funding-event rows in the entire score block) is an explicitly conservative reconciliation diagnostic, not a mathematical rounding-error guarantee. Using all scheduled event rows is intentional. Actual ledger discrepancy is retained. Positive net must exceed B, and block/pooled paired improvement must exceed the summed corresponding arm allowances. These changes strengthen the prospective economic screens and do not promote a historical failed gate.

Reapplying evaluation NumPy/torch seeds after SB3 model load corrects a verified seed-overwrite path. Keeping legitimate liquidation/insolvency as a settled adverse shortened result avoids falsely reporting strategy losses as infrastructure errors; the stronger development gate additionally requires every OFF stream to reach full horizon. Unexpected boundaries remain integrity errors. Actual timestep-zero state_dict files supplement matched hashes. All amendments precede any reviewed market fit or outcome.

Independent synthetic checks of post-load reseeding/repeatability, masked-versus-unmasked scripted economics, numerical-margin gates, and shortened adverse results passed as part of 17 source/synthetic unit tests. This is implementation evidence for these bounded paths, not completion of the separate implementation-readiness review or a market performance result.
