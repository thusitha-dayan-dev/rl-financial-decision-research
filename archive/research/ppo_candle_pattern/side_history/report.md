# Direction was learned, then weakened during participation-only adaptation

Seed 42 correctly separates both profitable directions at the starting actor and after 1,280 and 2,560 participation-only updates. At the saved 3,840 endpoints it chooses SHORT for both orders. This happens in both the double-weight control and coverage sibling, so it is not specific to relocating 16 training rows. The exact first failing update is unavailable: localization is to the interval (2,560, 3,840].

| Participation-only updates | Seed 42: correct profitable groups | Seed 43 | Seed 44 |
|---|---:|---:|---:|
| 0 | 31/31 | 31/31 | 31/31 |
| 1,280 | 31/31 | 31/31 | 31/31 |
| 2,560 | 31/31 | 31/31 | 31/31 |
| 3,840 coverage | 0/31 | 31/31 | 31/31 |
| 3,840 double-weight sibling | 0/31 | 31/31 | 31/31 |

These are the same already consumed three action-study banks, evaluated at every checkpoint, conditional on taking a trade. Both mirrored directions and repeated null twins must all be correct for a group. On original training inputs the same pattern holds: all seeds get 37/37 profitable groups through update 2,560, then seed 42 gets 0/37 at both endpoints. Zero correct complete groups means one direction fails, not every individual action.

## Concrete code mechanism: unused direction weights were still decayed

The participation loss is BCE on `raw_enter - raw_wait + log(2)`. Output row 2 is the conditional direction score, and does not appear in that loss. The output tensor remains one combined parameter: autograd produces a zero row-2 task gradient, not a missing gradient for a separately frozen parameter. All 15 saved-endpoint checks confirm exactly zero direct row-2 gradient.

The optimizer nevertheless includes the full output tensor in Adam, with learning rate 3e-5, weight_decay=1e-4, betas=(0.9,0.999), eps=1e-8 and decoupled_weight_decay=False. For the unused row, coupled decay supplies g_t = 1e-4 * theta_t to Adam. A zero task gradient therefore does not keep its weights fixed.

| Seed | Initial direction weight norm | At 1,280 | At 2,560 | At 3,840 |
|---|---:|---:|---:|---:|
| 42 | 0.417751 | 0.101153 | 0.00659489 | 0.0000415924 |
| 43 | 0.406617 | 0.0935668 | 0.00537620 | 0.0000264329 |
| 44 | 0.408111 | 0.0944515 | 0.00548244 | 0.0000282386 |

All three norms fall by more than 99.99%. An independent implementation of the zero-task-gradient Adam recurrence, operating only on saved weight arrays in float64, reproduces the saved row weights/bias at 1,280 and 2,560 within 8e-8 maximum absolute error and at 3,840 within 2.5e-9. This is numerical evidence for the decay mechanism, not merely correlation with elapsed updates. It uses no model forward/backward or optimizer.step and does not retrain anything. The float64-versus-float32 difference is explicitly retained. [Recurrence check](decay_check.json), [source](decay_check.py).

This is a problem in preserving learned direction during this focused supervised adaptation. It is not an Adam implementation defect, a confirmed BTC reward bug, or evidence that the original actor could never recognize the synthetic direction.

## Shared features also matter: do not blame shrinkage alone for the sign flip

Using saved hidden activations and side weights, without modifying checkpoints, seed 42 at update 3,840 gives:

| Algebraic combination | Correct fit profitable groups /37 | Correct consumed-bank profitable groups /31 |
|---|---:|---:|
| Current hidden + current side head | 0 | 0 |
| Current hidden + initial side head | 37 | 31 |
| Initial hidden + current side head | 37 | 31 |
| Initial hidden + initial side head | 37 | 31 |

The shared actor features changed while the untrained directional output decayed. Either original component restores directional signs in this frozen comparison; the failure occurs in their current combination. Thus decay explains the shrinking output row, but shrinkage alone on the initial representation does not reproduce the classification failure. These diagnostic combinations are not newly trained policies or economic evaluations.

Seeds 43/44 retain correct deterministic signs, but their final side logits are near zero. The large original signed margins have collapsed in all seeds; retaining a correct argmax is weaker than retaining a confident or robust directional distribution. No sampled/noise robustness result is implied.

![Saved side history](history.png)

## Completed-work ledger and next decision

Completed: three original policy loads; 15 frozen checkpoint evaluations on the same 544 saved fit/evaluation inputs (8,160 rows); 15 zero-gradient mechanical checks; source and checkpoint identity verification, original-model/initial-actor tensor equality, final output/sign parity, saved hidden/head attribution, and zero-task-gradient scalar-array Adam recurrence. Zero training, optimizer calls, environment steps or new data generation. Internal verification only; no independent review claimed. Root predecessor bytes remain under baseline/.

Earlier evidence had established endpoint failure; this study locates its emergence and identifies an unintended decay path in the participation-only adaptation. It does not identify the exact crossing update or establish a complete training-trajectory cause. The current BTC baseline and reward remain unchanged. Original binary PASS, full-action MIXED and prior market gates retain their scopes.

The next justified corrective comparison is to protect the conditional-side output from updates during the same participation-only continuation, keeping the starting actor, shared-layer learning, target, row weights, update budget and cutoff derivation rule matched. Exclude or separately freeze the side row rather than disabling all weight decay; merely masking its task gradient is insufficient. Shared representation drift may still affect direction, so success must include joint WAIT/LONG/SHORT and margins, not just entry scores. No such corrective fit is launched here.

[Plan](plan.md) · [All saved profiles](output/results.json) · [Source audit and frozen inference](run.py) · [Saved-only verifier](readout.py) · [Verification](verification.json)
