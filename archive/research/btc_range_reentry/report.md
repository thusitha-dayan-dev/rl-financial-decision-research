# Did the hourly BTC policies miss a prior-day range re-entry edge?

**NO_CONSISTENT_EDGE.** All three blocks exceeded the support floor. A LONG after reclaiming the previous day's low, or SHORT after falling back below its high, lost money on average in every later block at both cost levels. The point-in-time signal used completed closes only. The earlier fit-period inventory contained 738 occurrences and supplied no outcome labels for rule selection. All 810 later occurrences in the prescribed mandate windows had a matched non-event control.

| Later development block | Events | Long / short | Matched weeks | Profitable at base | Mean base / stress net (equity bps) | Base / stress excess over control (bps) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 331 | 156 / 175 | 29 | 32.9% | −4.58 / −9.32 | −4.02 / −5.21 |
| 2 | 270 | 125 / 145 | 30 | 27.4% | −7.28 / −11.57 | +1.73 / +1.85 |
| 3 | 209 | 105 / 104 | 30 | 39.2% | −3.97 / −8.31 | +3.00 / +3.11 |

Pooled base hit rate was 32.7% (approximate 95% interval 29.2–36.3%). Mean base net was −5.32 bps [−7.36, −3.10]. Under stress, 26.4% of events were profitable [22.8%, 30.1%] and mean net was −9.81 bps [−11.89, −7.48]. Pooled paired uplift was −0.29 bps [−3.38, +2.60] at base and −0.71 [−3.84, +2.31] at stress. Controls matched direction, inside-range movement, timing window, and proximity to the relevant boundary. Some were reused (183, 157 and 129 distinct control timestamps). Results describe overlapping isolated trades with native stops, fees, funding, delayed entry and a 96-bar cap. Each starts at 10,000 USDT, so one equity bp equals one USDT. The hit rates measure positive net cash under these rules.

![Development block net and matched excess](comparison.png)

## What the BTC PPO actually requested

Base-cost requests were aligned with eligibility on the following close. The policies can be occupied or cooling down at different timestamps. Each row uses the same BTC history and a separately trained policy.

| Seed | Eligible / 810 | WAIT | Pattern side | Opposite side | Mean model P(WAIT) | Mean base net of taking pattern side where policy waited |
|---|---:|---:|---:|---:|---:|---:|
| 42 | 305 | 300 | 3 | 2 | 54.3% | −4.95 bps |
| 43 | 44 | 41 | 2 | 1 | 45.3% | −11.34 bps |
| 44 | 266 | 255 | 10 | 1 | 56.4% | −3.86 bps |

The last column is a descriptive join of saved opportunity outcomes and actual WAIT requests. It values the specified trade from a common flat account. It does not simulate replacing the policy, changing later occupancy, or always taking the opposite direction. Model action probabilities describe its choice distribution; economic hit rates describe outcomes. Deterministic deployment picks the highest-scoring action of three, so WAIT can win below 50%.

Internal checks verified checkpoint/scaler and calendar binding, all 171 saved base-cost mandate ledgers, action/eligibility alignment, and exact greedy agreement on reconstructed prefixes containing eligible events. Scoring preserved recurrent history and account state from each mandate reset. Numeric probabilities were reconstructed on CPU. The fixed flat-account economic labels are separate from these policy-state measurements. Earlier BTC diagnostics used different policies/timing or selected states; this result applies specifically to the matched hourly BTC baseline and this named pattern.

**Decision.** Close this candidate. The models often waited, but trading the named pattern on those timestamps would have produced negative mean outcomes. Its absence from their decisions does not identify a failure to learn a useful action. Previously consumed development periods, overlapping outcomes, a single market, approximate week-bootstrap intervals and simulator costs limit generalization. A new attribution study requires an independently motivated, observable signal with repeatable positive after-cost value. Selecting a new direction, cutoff or exit after seeing these results would be a new hypothesis. The general mechanism behind BTC losses remains unresolved.

[Frozen protocol](protocol.md) · [All block and seed statistics](results.json) · [Saved events and policy measurements](output/)
