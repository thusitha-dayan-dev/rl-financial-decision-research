# v4.27 nested Trade/HOLD test — completed

Accepted run: `20261002T033448Z`, completed 2026-10-02 Asia/Colombo.
The requested bounded experiment is complete; no training command is required.

## Conclusion

None of the six real model/horizon combinations passes the prespecified screen
at either crossing assumption. Of 18 real outer cases, 13 select HOLD because no
threshold qualifies on both earlier windows. The other five trade and all five
lose after fees, crossing and funding in the later window. HOLD means zero
exposure and zero PnL, not a profitable forecast. Selection reduces trading and
losses in these five cases relative to threshold zero, without establishing edge.

This tests whether a limited, earlier-data-selected confidence threshold rescues
the fixed-horizon signals. It does not. It does not prove that every possible
feature, strategy or future model must fail, or identify a single original PPO
bug. The evidence points to insufficiently stable cost-covering predictive
performance for these recipes. More PPO steps are not supported by this result.

## Real model results

Net values below are **bps per opportunity**, including HOLD windows in the
denominator, at the primary hypothetical crossing of 1 bp per side. They are
not portfolio return percentages. Stress uses the identical actions at 5 bps
per side. Taker fee is 5 bps on each executed notional in both scenarios.

| Horizon | Model | Fold 1 | Fold 2 | Fold 3 |
|---|---|---:|---:|---:|
| 1h | Ridge | HOLD | HOLD | HOLD |
| 1h | Tree/context301 | HOLD | -0.1214 (12 trades) | HOLD |
| 4h | Ridge | -1.9255 (515 trades) | -0.3409 (11 trades) | -0.3351 (98 trades) |
| 4h | Tree/context301 | HOLD | HOLD | HOLD |
| 12h | Ridge | -0.1242 (65 trades) | HOLD | HOLD |
| 12h | Tree/context301 | HOLD | HOLD | HOLD |

The corresponding five stress results are -0.1407, -5.2342, -0.4118,
-0.9640 and -1.3766 bps/opportunity. Two selected outer cases have fewer than
the 20 trades required by the screen. Threshold selection only enforces the
minimum on earlier inner windows; later trade frequency is allowed to differ.

One of 18 shuffled outer cases trades (4h Ridge fold 2), also negative. The
12h Ridge threshold-zero control is positive in fold 3 (+1.3587 bps), but its
shuffled counterpart is higher (+3.3846); it is not a basis for selecting that
horizon. All other real threshold-zero cases are negative under primary costs.

Full real/shuffled, selected/zero and primary/stress rows with gross, fee,
funding and crossing components are in the accepted run's `report.md` and
`results.json`. Individual decisions preserve every candidate's two-window
evidence. No threshold or horizon was changed after observing results.

## Implementation and interpretation

72 inner models were fitted with phase-balanced stride-5 anchors; 36 pinned
v4.26 outer models were reused. Each threshold was written before loading that
arm's outer forecasts or execution outcomes. Training label endpoints precede
the relevant scoring start. Signals use completed candles; simulated entry is
the next candle close, with exit 1/4/12 hours later. This 15-minute delay changes
the payoff relative to the undelayed training target and earlier fee-only
diagnostics. Failure here is not a pure threshold-only result or proof that
immediate executable entry would behave identically.

Constant unit raw-entry notional, historical funding and adverse fills are
accounted for directly. Funding events satisfy entry < event <= exit. Results
do not simulate compounding, leverage, liquidation or guarantee actual fills.
Crossing assumptions are hypotheses, not historical execution calibration.
All windows are reused TRAIN data; validation/test remain untouched. One
shuffled control and repeated TRAIN exploration limit statistical inference.

## Verification and limitations

- Full suite: 158 tests passed. Coverage includes long/short accounting,
  funding boundary ownership, HOLD, strict thresholds, trade minimum, purge,
  delayed endpoints and unchanged actions across cost scenarios.
- Fresh verify reloaded all 72 inner and 36 outer models and exactly reproduced
  predictions, threshold decisions, saved potential costs and outer summaries.
- All 319 saved artifact hashes and nested source/data/runtime pins verified.
- A separate scalar cash-ledger calculation checked 1,116 selected cost entries
  using direct funding slices rather than the study's cumulative-sum helper.
- TRAIN timestamps have zero gaps from the expected 15-minute interval.
- Independent agent review was attempted but unavailable because the reviewer
  stopped at its usage limit. Self-review, tests and reproducibility checks
  completed; they are not represented as independent agent approval.

Runtime for fitting/evaluation before final verification was 130.55 seconds.
The existing 5-hour/20-minute cooling policy remains in the runner and was not
due during this short experiment. Existing sources and prior run artifacts
were preserved. The collector heartbeat remains paused.

## Next research decision

Do not deploy this signal or start another large PPO/threshold sweep. The next
useful step is a new prespecified economic signal hypothesis and target/entry
design, with simple cost-inclusive baselines first. Training longer on the
current setup is not evidence-supported. Evaluate any redesigned candidate on
new, appropriately reserved chronological evidence; repeated reuse of these
TRAIN windows cannot establish generalization. No additional experiment has
been started automatically after this completed bounded test.

Audit command (does not train):

```powershell
python experiments/selective_horizon.py verify --out versions/version4.27_selective_horizon/20261002T033448Z
```

Full reproduction is `python experiments/selective_horizon.py run`; it creates
a new attempt and is unnecessary now. The supplementary scalar audit is saved
as `audit_saved_costs.py`; its verified counts are in `completion_review.json`.
