# Final settlement values around the known candle boundary

Seed 44 overvalued losing trades well inside the WAIT region as well as immediately below the boundary. Seed 43's wrong-sign estimates on held-forward charts were concentrated in the upper half of the WAIT region. These are final online Q values at the last forced WAIT after committing to a trade. The direct target is its base-cost terminal reward. The decision is already committed at this step.

## Matched boundary pairs

For the training bank and each of three held-forward banks, select the largest amplitude below 2.5% and the smallest at or above it, separately for LONG and SHORT. Match candle order and committed direction, collapse identical signal-future twins and score the cue-aligned side for both frozen models. Magnitude is max(abs(expm1(eight preceding log closes))), the fixture's exact rule. The four boundary comparisons use two mirrored directions each; they are eight directional pairs, not eight independent markets. Paired backgrounds differ and positive payoff sizes can vary.

Seed 44 assigned positive final Q below and above in all 8 directional pairs. Seed 43 did that in 3/8. All 8 realized below-boundary rewards were negative and all 8 above-boundary rewards positive. In held-forward bank 1, the nearest SHORT amplitudes were 2.458% and 2.522%. Realized returns were -0.089 and +0.453, seed 43 forecast -0.091 and +0.461, seed 44 forecast +0.163 and +0.230 (100 log equity-return units). [Every matched pair](nearest_pairs.csv).

## Breadth and direction

The lower half of the generator's WAIT amplitude range (1.80% to below 2.15%) defines far WAIT. The upper half runs from 2.15% to below 2.50%. The 2.15% midpoint is descriptive, fixed from the generator range before inspecting Q values. Each background contributes one chart per direction after removing identical twins.

| Split / band | Distinct backgrounds | Final Q positive, seed 43 LONG / SHORT | Final Q positive, seed 44 LONG / SHORT |
|---|---:|---|---|
| Training / far WAIT | 15 | 0 / 0 | 9 / 15 |
| Training / near WAIT | 12 | 0 / 0 | 3 / 12 |
| Held-forward / far WAIT | 18 | 0 / 0 | 11 / 18 |
| Held-forward / near WAIT | 25 | 3 / 2 | 9 / 25 |

Among far held-forward charts, seed 44's LONG averaged almost zero (range -0.00059 to +0.00035), SHORT averaged +0.0396, while the realized averages were -0.0887 and -0.0890. Seed 43 averaged -0.0906 in both directions. All 29 above-boundary held-forward backgrounds had positive predictions for the profitable direction in both mirrored orders for both models.

The cue-aligned side and seed 44's original greedy side differ on four training and four held-forward below-boundary direction/background combinations. On the actual chosen entries in the far-WAIT region the final Q was positive on 20/30 training and 25/36 held-forward direction/background combinations. Against the previous saved settlement trace, all original row actions reproduced exactly and final values agreed within 0.000001. Source, input and checkpoint hashes verified. [All rows](charts.csv) · [Band aggregates](bands.csv) · [Figure](amplitude.png) · [Readout code](../boundary_trace.py).

Close the boundary-only explanation. These observations localize a direction-dependent terminal valuation error across the losing region. They do not establish its training-time cause, change the original gate or justify promotion to a market comparison.
