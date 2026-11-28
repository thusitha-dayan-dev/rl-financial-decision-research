# Entry-clock comparison — complete

All three signal seeds pass the unchanged registered synthetic gate; all
three null controls are valid. Six fresh65,536step fits (393,216total).
This is a known-edge synthetic learning result, not real-market profit.

## Paired final results

Net is simulated USDT per128step episode, averaged over32episodes in each
stream, at1000USDT entry notional and10000USDT starting equity.
Baseline and treatment share seeds/paths within each stream. Deterministic
and sampled streams use different paths; their raw gap is not a sampling effect.

| Arm | Seed | Stream | Baseline net | Clock net | Difference | Rule capture | Trades old → new | DD old → new |
|---|---:|---|---:|---:|---:|---:|---|---|
| signal | 42 | deterministic | -4.7192 | 6.4782 | +11.1974 | 62.2% | 451 → 227 | 0.148% → 0.081% |
| signal | 42 | sampled | -32.2873 | 8.0592 | +40.3466 | 64.4% | 914 → 199 | 0.534% → 0.058% |
| null | 42 | deterministic | -2.9061 | 0.0000 | +2.9061 | 0.0% | 68 → 0 | 0.144% → 0.000% |
| null | 42 | sampled | -33.9686 | -3.0471 | +30.9215 | -24.4% | 914 → 125 | 0.532% → 0.192% |
| signal | 43 | deterministic | 0.0843 | 6.6792 | +6.5949 | 63.3% | 1 → 225 | 0.007% → 0.067% |
| signal | 43 | sampled | -31.9250 | 6.1189 | +38.0439 | 53.3% | 860 → 198 | 0.445% → 0.083% |
| null | 43 | deterministic | 0.0000 | 0.0000 | +0.0000 | 0.0% | 0 → 0 | 0.000% → 0.000% |
| null | 43 | sampled | -32.3685 | -3.2592 | +29.1093 | -28.4% | 842 → 113 | 0.489% → 0.158% |
| signal | 44 | deterministic | 0.1814 | 9.1718 | +8.9904 | 76.5% | 2 → 209 | 0.006% → 0.057% |
| signal | 44 | sampled | -13.4600 | 5.4686 | +18.9286 | 49.9% | 352 → 186 | 0.241% → 0.058% |
| null | 44 | deterministic | 0.0000 | 0.0000 | +0.0000 | 0.0% | 0 → 0 | 0.000% → 0.000% |
| null | 44 | sampled | -8.9379 | -3.4621 | +5.4758 | -31.6% | 222 → 88 | 0.214% → 0.157% |

## Training within the restricted environment

Compare untrained versus trained policy under the same new entry restriction.
This helps distinguish the final positive result from cost reduction alone;
it does not decompose all causal mediators of the intervention.

| Arm | Seed | Zero det | Final det | Zero sampled | Final sampled | Adam updates |
|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | -9.2749 | 6.4782 | -5.8311 | 8.0592 | 2048 |
| null | 42 | -6.5437 | 0.0000 | -5.8311 | -3.0471 | 2048 |
| signal | 43 | -0.9120 | 6.6792 | -5.7346 | 6.1189 | 2048 |
| null | 43 | -3.1279 | 0.0000 | -5.7346 | -3.2592 | 2048 |
| signal | 44 | 0.0000 | 9.1718 | -5.8941 | 5.4686 | 2048 |
| null | 44 | 0.0000 | 0.0000 | -5.8941 | -3.4621 | 2048 |

## Costs and request telemetry

Totals across32episodes. Gross already includes adverse execution slippage.
Clock eligibility is256steps per stream; policy still samples all4096steps.
Blocked requests therefore remain evidence of redundant decisions, not extra fills.

| Arm | Seed | Stream | Gross | Fees old → new | Funding | Clock blocked | Occupied requests | Long / short entries |
|---|---:|---|---:|---|---:|---:|---:|---|
| signal | 42 | deterministic | 430.6004 | 451.0120 → 226.9980 | -3.7000 | 2724 | 617 | 95 / 132 |
| signal | 42 | sampled | 456.1992 | 913.9960 → 199.0040 | -0.7000 | 2123 | 425 | 96 / 103 |
| null | 42 | deterministic | 0.0000 | 67.9960 → 0.0000 | 0.0000 | 122 | 0 | 0 / 0 |
| null | 42 | sampled | 26.9988 | 913.9960 → 125.0060 | -0.5000 | 1948 | 206 | 60 / 65 |
| signal | 43 | deterministic | 435.0056 | 1.0020 → 224.9720 | -3.7000 | 2765 | 592 | 94 / 131 |
| signal | 43 | sampled | 392.4008 | 860.0000 → 197.9960 | -1.4000 | 2168 | 388 | 92 / 106 |
| null | 43 | deterministic | 0.0000 | 0.0000 → 0.0000 | 0.0000 | 0 | 0 | 0 / 0 |
| null | 43 | sampled | 9.4008 | 841.9940 → 112.9960 | 0.7000 | 1762 | 138 | 60 / 53 |
| signal | 44 | deterministic | 506.1996 | 1.9960 → 209.0020 | 3.7000 | 1950 | 459 | 123 / 86 |
| signal | 44 | sampled | 362.7992 | 352.0160 → 186.0040 | 1.8000 | 2074 | 363 | 102 / 84 |
| null | 44 | deterministic | 0.0000 | 0.0000 → 0.0000 | 0.0000 | 0 | 0 | 0 / 0 |
| null | 44 | sampled | -21.5980 | 222.0100 → 87.9900 | 1.2000 | 1561 | 114 | 50 / 38 |

## Verification

-437software tests passed and pre-fit independent source review completed.
- Six exact65,536step final model/normalizer pairs and83artifact hashes verified.
- Twelve treatment final evaluation streams reproduced exactly after reload.
- Preserved baseline12final and12zero streams reproduced before fitting.
- All18reference arrays/metrics unchanged; initial policy weights and training paths matched.
- Independent requested-action ledger reconstruction passed all42saved streams.
- Runner plus independent verification: 1006.140active seconds (16.77minutes), within7200seconds.
- No market/test rows, production changes, collector restart or live orders.

Independent review does not repeat model inference or regenerate mids;
it reconstructs execution from saved requested actions/mids, checks fingerprints
and checkpoint endpoint metadata, and recomputes the gate. See the receipt limitations.

See [conclusion](conclusion.md), [next bridge design](next_bridge_design.md),
[protocol](protocol.md), and [review](review.md). No new fit is pending.

Read-only integrity command:
```powershell
python experiments/entry_clock_comparison.py verify
```
