# Action-mask pilot: completion review

Decision: do not promote entry masking to production or automatically extend this
pilot to 2M steps. The mask works mechanically, but this single-seed comparison
does not support it as a performance remedy. This does not prove that masking
cannot help at other budgets/seeds, or identify a single cause of all losses.

## Exact endpoint and integrity

Both fresh seed-42 arms completed 262144 transitions, 16 complete PPO rollouts
and 160 optimizer epochs. Neither resumed. Model/normalizer contracts, result and
summary hashes, source/data/runtime pins, and the original baseline pair passed
fresh verification. All 32 telemetry records have finite losses and consecutive
endpoints. Held-out test performance was not evaluated; its hash was checked only.

The seven mask regression tests passed again after completion. The earlier full
84-test regression and smoke/recovery checks remain in readiness.json; they were
not all rerun for this reporting-only follow-up. Production source/configuration,
the pinned pilot runner and adapter, and all saved models were preserved.

## Final validation (real execution costs and historical funding)

| Metric | Mask off | Mask on |
|---|---:|---:|
| Return | -23.1111% | -30.4099% |
| Maximum drawdown | 23.8618% | 31.7707% |
| Trades | 369 | 589 |
| Profit factor | 0.5607 | 0.6193 |
| Average net trade P&L | -$6.2632 | -$5.1630 |
| Fees | $566.34 | $883.93 |
| Reported slippage component | $1004.54 | $1568.29 |
| Funding paid (negative is received) | $10.58 | -$79.69 |
| Long exposure | 11.78% | 2.49% |
| Short exposure | 8.77% | 30.74% |

Masked return is 7.2988 percentage points worse and there are 220 more trades.
Better win rate/profit factor/mean loss per trade did not produce a better final
portfolio result. Do not add reported slippage to a P&L already based on execution
prices; that would count it twice. See post_pilot/validation_replay.json for the
audited raw-price/execution-cost/fee/funding decomposition of each actual path.

| Actual-path accounting | Mask off | Mask on |
|---|---:|---:|
| Raw-price P&L before execution-price effects | -$463.92 | -$250.28 |
| Execution-price cost (spread and slippage together) | $1270.28 | $1986.48 |
| Fees | $566.34 | $883.93 |
| Funding paid | $10.58 | -$79.69 |
| Net trade-ledger P&L | -$2311.11 | -$3040.99 |

Both raw-price sums are negative. More costs explain most of the difference
between these particular portfolio paths, but this accounting is not a causal
claim about what either policy would do in a cost-free environment. Replayed
equity matched both saved 43186-bar curves to 1.82e-12 dollars. Per-trade accounting
identities agreed within 1.67e-6 dollars; small float32 ledger/equity summation
differences were below $0.002 and cannot explain the reported losses.

In final validation the masked policy entered at **all 589 eligible states**.
Their mean HOLD/LONG/SHORT probabilities were 31.67%/31.30%/37.03%. The unmasked
policy entered at 369 of 16626 eligible states (2.219%), with mean probabilities
34.40%/32.65%/32.95%. These averages follow different account/LSTM histories, not
matched decision states. They explain why a relatively small probability ordering
change can cause a large argmax turnover difference; neither is a calibrated
probability of earning a profit.

The zero-friction output in pilot_run.log belongs to the scheduled 250000-step
evaluation, not the final 262144-step endpoint. It is not a matched final-arm cost
ablation. No best intermediate snapshot was selected.

## What the mask changed

Training eligibility was 5809/262144 (2.216%) without masking and 5643/262144
(2.153%) with masking. The masked run had **zero blocked non-HOLD actions** and
zero blocked-state entropy. The unmasked run produced 168945 redundant non-HOLD
actions. Mechanistic correctness is established for the tested paths, but merely
removing those choices did not increase the number of useful entry decisions.

Eligible-state entropy remained near ln(3)=1.0986 in both arms. The final global
entropy loss of approximately -0.0225 for masking versus -1.0984 without masking
primarily reflects the many forced-HOLD rows. It is not evidence that the model
became confident in its trade decisions. Telemetry entropy was sampled every 16
collector calls and is descriptive, not a full-state or unbiased estimate.

## Predeclared frozen-policy train-window replay

The existing protocol was replayed: three fixed training windows at 20%, 50% and
80%, 4096 bars each, 128 causal HOLD warmup, deterministic actions and sampled
actions with RNG seeds 101/202/303. Models and normalizer statistics stayed frozen.
This is in-sample diagnostic evidence, not an independent profitability test.

| Mode | Mask off mean return | Mask on mean return | Off / on mean trades |
|---|---:|---:|---:|
| Deterministic | -2.4992% | -2.1801% | 30.67 / 60.67 |
| Sampled | -4.7324% | -5.6071% | 61.22 / 61.78 |

All 18 sampled window outcomes were negative. The deterministic training-window
mean improved slightly while full validation worsened; this is mixed evidence,
not a stable masking benefit. The sampled eligible probabilities of entering were
65.92% and 68.33%, with eligible entropy 1.0983 and 1.0937 respectively. They remain
close to a three-way uncertain policy despite very different argmax trade paths.
Sampled entry eligibility was only 2.325% and 2.148% of bars respectively.

The diagnostic checks probabilities, mask/environment gate agreement, unchanged
account normalization, unchanged saved pairs and normalizer statistics, and trade
ledger/equity agreement within one cent. Open endpoint positions are closed with
real costs. All 24 records reproduced exactly in a second execution after the
diagnostic script's final interface was frozen.

## Implementation and next decision

Added experiments/v413_post_pilot.py as a reproducible post-pilot audit. It verifies
the exact final pairs, replays the predeclared training windows, and reuses the
existing validation accounting audit. No training behavior was changed because
the evidence does not establish a new implementation defect to repair.

The earlier entropy comparison also failed to show a stable benefit from lowering
entropy. This pilot therefore does not justify either setting change as a fix.
Do not repeat the earlier linear cost-visibility or matched-state probes unchanged;
those reports already exist under version4.11 and version4.12.

Before another expensive training comparison, the next research question is whether
entry-state credit assignment gives a useful learning signal. A bounded follow-up
should collect fresh training rollouts from frozen pairs and measure critic residuals,
advantages and actor/entropy/critic gradient contributions separately for eligible
and blocked states. It must distinguish global averaging over roughly 98% blocked
rows from actual gradient interference, without initially changing gamma, reward,
network or loss scaling. That is a proposed measurement, not a diagnosed bug or
permission to multiply actor losses blindly. If unsupported, revisit the economic
decision/holding design and predictive signal rather than run another long batch.

This pilot and its post-run replay are complete. There is no newly justified full
training command. To reproduce these diagnostics from the project root:

```powershell
python experiments/v413_post_pilot.py --verify-only
python experiments/v413_post_pilot.py
python experiments/v413_post_pilot.py --validation-replay
```

These commands perform verification/inference only; the default command uses
training data and the final command replays the already-used validation data.

## Subsequent authorized audit

The proposed entry-credit measurement has now been completed on both frozen pairs
using three rollout seeds (98304 transitions, no optimizer updates). See
[entry_credit_audit/report.md](entry_credit_audit/report.md). It found weaker
entry-state critic fit and large unmasked blocked-state gradient contributions,
but no new confirmed reward/gradient implementation bug. A critic-weighting
comparison is proposed there; it has not been implemented or trained.
