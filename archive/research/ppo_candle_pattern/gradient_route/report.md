# Frozen actor/critic gradient route — complete

**No consistent critic-cancellation mechanism was established at the six tested anchors.** The mean predicted next-step WAIT contrast increased at every anchor. Carried Adam first-moment contributions favored WAIT in all twelve minibatches. The corresponding directional contrast had no consistent positive change. These observations help locate persistent abstention in this synthetic recipe, but are not an Adam bug, a causal account of the historical fit, or a demonstrated market repair.

The approved diagnostic used the original explicit-cue policies at updates 32 and 64 for seeds 42/43/44. One fresh 512-transition generated-fit rollout per anchor supplied two 256-valid-row native recurrent minibatches. Observation RMS was frozen. We used the fixed current training recipe, including dropout for gradient evaluation and native valid-row advantage normalization. There were 3,072 environment transitions and **zero policy optimizer steps**. A separate three-number disposable Adam check validated the arithmetic. Original weights, optimizer moments and normalizer statistics were asserted unchanged at all anchors. The active market controller was not altered.

## Registered contrasts and all results

D is the mean cue-signed LONG-minus-SHORT logit difference across all 128 fit-bank starting cases. Increasing D favors correct direction on average. W is mean WAIT-minus-average-LONG/SHORT logits; increasing W favors abstention. Both are eval-mode, zero-recurrent-state contrasts on balanced mirrored backgrounds. The table reports mean first-order changes predicted from two minibatches, **not measured probabilities, realized policy changes or profit**. The two batches use the same frozen saved Adam state; they are not sequential optimizer steps.

| Seed | Checkpoint update | Fresh first actions, correct / wrong / WAIT | Predicted ΔD × 10⁶ | Predicted ΔW × 10³ | Carried moment term in ΔW × 10³ | Current critic term in ΔW × 10³ |
|---|---:|---|---:|---:|---:|---:|
| 42 | 32 | 20 / 13 / 143 | -1.257 | +9.802 | +9.202 | +0.0505 |
| 42 | 64 | 1 / 1 / 174 | +0.027 | +6.864 | +6.207 | -0.0001 |
| 43 | 32 | 17 / 15 / 144 | -0.491 | +2.642 | +3.126 | +0.0162 |
| 43 | 64 | 2 / 3 / 171 | -11.838 | +0.851 | +1.639 | +0.0015 |
| 44 | 32 | 14 / 10 / 152 | -0.869 | +6.156 | +6.423 | +0.0122 |
| 44 | 64 | 1 / 0 / 175 | -1.998 | +0.906 | +0.229 | +0.0001 |

Each action-count row contains 176 first decisions. At the final checkpoints there were only 1/2/1 correct requests and 1/3/0 wrong requests for seeds 42/43/44. This limited fresh support constrains gradient interpretation; no extra sample was collected to change it. Very small directional values, including the +0.027 × 10⁻⁶ estimate, should not be treated as meaningful improvement or robust evidence of sign. No significance test or new pass threshold was introduced.

## What the decomposition shows

1. **Current critic terms are small on these contrasts and have mixed directional signs.** Shared-feature actor/critic gradient cosines ranged approximately −0.123 to +0.289. Those vector angles alone do not measure economic harm. After projecting the analytic Adam displacement onto D, the current critic contribution is not consistently opposite the actor at all anchors. This does not support removing the critic or rerunning the old value-weight sweep.
2. **Carried first moments favor WAIT.** The carried-moment component increases W in all twelve minibatches, often exceeding the current actor contribution. Entropy contributes against W in all twelve. At seed 44/update64, the current actor contribution is larger than the carried contribution, so momentum is not the only source. The six anchor means of total ΔW remain positive.
3. **Direction learning is locally weak/mixed.** Seed42/update32 has a positive current actor contribution to D offset mainly by the carried moment term. Other anchors have mixed actor signs. The data do not establish that each first-decision favorable logit gradient becomes a favorable shared-parameter step on the balanced contrast. A raw output-logit gradient and a parameter-space optimizer displacement are different measurements.

We retain the actual combined global gradient clipping and coupled weight decay. The decomposition divides every numerator component by the **same denominator computed from the combined next second moment**. Contributions from actor, weighted critic, weighted entropy, old first moment and weight decay reconcile to the analytic total. These are algebraic attribution terms, not outcomes of running separate actor-only/critic-only optimizers. Critic effects on the shared denominator and global clipping are not separately removed. Carried moments include historical mixed loss and regularization contributions; they do not prove a defect in Adam, and setting momentum to zero is not validated by this diagnostic.

## Verification and scope

All six model/scaler identities matched existing endpoint receipts. Twelve minibatches passed support and component/group reconciliation. Their native KL estimates were below 0.075, so the registered KL check would permit each hypothetical step considered alone. Global clipping coefficients ranged about 0.486 to 1.0. The toy Adam prediction agreed with PyTorch to below 10⁻¹⁵ on the disposable tensor. All six models, optimizer states and RMS objects remained unchanged by runtime identity assertions.

The saved-only readout reconstructed first-action counts from the 64×8 rollout tensors and the original generated design, checked targets equal advantage plus value, finite arrays, clipping factors, hashes and additive contrast arithmetic. These are internal checks. They do not independently replay autograd, certify the local linear prediction against a changed full policy, or reconstruct the original historical next updates. The source run saved aggregate gradient projections rather than every full parameter gradient. No independent review is claimed.

The fitting bank and checkpoint states are reused development evidence. There are only six anchors, one fresh rollout and one dropout trace per minibatch; anchors begin after WAIT preference already grew. This does not identify how collapse began or quantify its share of BTC losses. The frozen-RMS trajectories intentionally differ from continued online-normalizer training. Market prediction is outside this diagnostic.

## Completed ledger and next decision

Completed the fixed six anchors, all 3,072 generated transitions, actor/critic/entropy gradients, analytic Adam attribution, tensor immutability checks and saved-only verification. No run failed and no extra fit was launched. Close this diagnostic. Do not reset Adam, remove the critic or modify the active market models on these observations. Complete the registered BTC/ETH/SOL study; keep the unresolved question focused on why early conditional actor learning fails to become a reliable action before abstention dominates. Any further intervention needs a distinct prospective discriminator, not another endpoint explanation.

[Plan](plan.md) · [Diagnostic code](run.py) · [Saved result](output/result.json) · [Saved verification](verification.json) · [Readout](readout.py) · [Source identities](sources.json) · [Predecessor documents](baseline/mapping.json)
