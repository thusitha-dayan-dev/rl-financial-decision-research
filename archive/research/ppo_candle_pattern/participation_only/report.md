# Can the actor learn when to wait?

All three copied actors entered every chart at the registered binary threshold of 0.50, both with retained Adam history and after resetting it. Each actor got 148/148 profitable fit charts and 0/108 no-edge fit charts correct. On the three previously consumed evaluation banks each scored 124/124 and 0/164. On each bank the 75% criterion for both kinds of group failed. This evaluates binary participation only. An ENTER on a profitable chart does not select its direction.

Each condition started with the same three final local factor-head PPO actors. Each copy received 1,280 full-batch GPU updates with 256 fit rows, using the existing soft cash target and eight past closes. These six supervised fits used 7,680 updates in total and zero PPO updates or environment steps. A startup input-type mismatch stopped the original attempt before its first update. The failure and its artifacts are preserved. The corrected input type matched the existing float32 actors.

| Seed | Fit BCE with retained Adam | Fit BCE after reset | Evaluation rank AUC with retained Adam | Evaluation rank AUC after reset |
|---|---:|---:|---:|---:|
| 42 | 0.5528 | 0.5458 | 0.115–0.164 | 0.769–0.816 |
| 43 | 0.5523 | 0.5169 | 0.220–0.250 | 0.992–0.997 |
| 44 | 0.5526 | 0.5367 | 0.002–0.006 | 0.935–0.967 |

The best constant fit prediction was 0.75988 with loss 0.55122. Resetting Adam improved the ordering of the two classes across all nine seed/bank combinations. AUC here describes how often a profitable chart ranks above a no-edge chart, counting ties by half. The lowest no-edge score on the three evaluation banks after reset was still above 0.68. AUC is a secondary descriptive measurement.

![Mean predicted entry probability after 1,280 updates](participation.png)

**Exploratory cutoff check.** After seeing the ordering, we maximized chart-level balanced accuracy on fit rows for each copy, resolving ties toward the larger cutoff. We applied each cutoff once to the three reused evaluation banks. Each entry below counts entirely correct groups pooled across the banks. The original decision criterion applies separately per bank.

| Adam state | Seed | Fit cutoff | Correct ENTER groups | Correct WAIT groups | Banks meeting both 75% floors |
|---|---:|---:|---:|---:|---:|
| Retained | 42 / 43 / 44 | 0.7570 / 0.7555 / 0.7556 | 0/31 each | 40/41 each | 0/3 each |
| Reset | 42 | 0.7641 | 1/31 | 38/41 | 0/3 |
| Reset | 43 | 0.7574 | 25/31 | 39/41 | 2/3 |
| Reset | 44 | 0.7611 | 17/31 | 38/41 | 0/3 |

Seed 43 missed four-chart profitable groups on the middle bank, scoring 4/7 there. A usable score ordering and a reliable decision across seeds are distinct outcomes. These thresholds are retrospective diagnostics on consumed banks.

**Capacity check.** A hand-set copy of the same architecture used the known absolute contrast of two past closes and classified all 544 charts correctly. This establishes representability on these charts. The witness received the planted rule directly. It supplies no evidence of learned weights, directional performance or market transfer.

**Decision.** Close the optimizer reset as a standalone repair. The focused training retained the original participation target, which adds probability mass for LONG and SHORT even when both trades lose. The next distinct question is whether a target that directly compares the better trade with WAIT gives more separation at the fixed action boundary. Saved-cash arithmetic using sigmoid((max(LONG,SHORT) minus WAIT)/10) changed zero binary labels among 544 charts. The fit mean target on no-edge charts fell from 0.45144 to 0.29177, while the profitable mean moved from 0.98496 to 0.98495. All three evaluation banks had the same qualitative target shift. This supports a single synthetic comparison changing only the target definition, starting from the same reset-state actors and retaining the 0.50 decision boundary. Learned action gains under that target remain untested. The BTC comparison requires its own evidence.

Internal saved-result verification covered completion hashes, predecessor inputs, source model/scaler hashes, exact matched starting actor tensors, matched optimizer settings, empty versus populated state, four matched banks, endpoints, group arithmetic and the capacity rule. The first fit had much denser first-row exposure than PPO. The fit copied a trained head and omitted critic and direction losses. The inference about optimizer history applies to that matched supervised comparison.
