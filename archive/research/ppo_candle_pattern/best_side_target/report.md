# Best trade versus WAIT on synthetic candles

Only seed 43 converted the change in training target into additional correct decisions. It abstained on 20 of 164 evaluation charts where both trades lost money, up from zero. Each seed still chose ENTER on all 124 profitable evaluation charts. The registered criterion required at least 75% entirely correct groups in each class on each bank. Zero of three seeds passed.

The new target was sigmoid((better retrospective trade cash minus WAIT cash)/10). Each actor received only the eight completed closes as input. Three copies used the same initial actor weights, empty Adam state, settings, full batch of 256 charts, and 1,280 updates as the saved summed-probability controls. Both conditions used the same 0.50 decision boundary. Total additional work was 3,840 supervised updates. The comparison measures participation on reused synthetic banks. Direction choice and trading returns require a joint policy evaluation.

| Seed | Fit WAIT correct | Bank 1 WAIT | Bank 2 WAIT | Bank 3 WAIT | All-correct evaluation WAIT groups | All-correct evaluation ENTER groups |
|---|---:|---:|---:|---:|---:|---:|
| 42 | 0/108 | 0/44 | 0/68 | 0/52 | 0/41 | 31/31 |
| 43 | 12/108 | 2/44 | 10/68 | 8/52 | 1/41 | 31/31 |
| 44 | 0/108 | 0/44 | 0/68 | 0/52 | 0/41 | 31/31 |

Each group contains four related charts. Seed 43 skipped all four in one no-edge group, two charts each in eight groups, and zero in 32 groups. All three original controls entered every chart. Seed 43 ranked the profitable cases above the no-edge cases within every evaluation bank (AUC 1.0), while most no-edge probabilities remained above the entry threshold. Seed 42 had AUC 0.631–0.703, below its original range of 0.769–0.816. Mean entry scores fell for both classes in every bank and seed.

![Mean entry scores for both targets](comparison.png)

The successive fit measurements at updates 640 and 1,280 show no-edge mean entry probability falling from 0.697 to 0.684 in seed 42, 0.673 to 0.571 in seed 43, and 0.689 to 0.637 in seed 44. These endpoints leave open whether the fixed budget caught the models at different stages of learning. The next discriminating comparison would continue both target conditions from their saved actor and Adam endpoints for one equal, prespecified additional budget, scoring only its final endpoint at 0.50. This stage closed at 1,280 updates. The target change alone has insufficient support for a market experiment.

Internal saved-result checks matched the initial probabilities on all banks, actor tensors, optimizer settings and state, fit inputs and group labels, target arithmetic, per-parameter update count, and parent and child artifact hashes. See [registered design](plan.md) and [bank-level measurements](summary.json).
