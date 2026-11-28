# Design evidence from an unchanged categorical actor

The twelve saved native_aux_route batches were decomposed without changing their policies, labels, sampling or reward. Native categorical probabilities were written exactly as entry probability times conditional side probability. Likelihood, auxiliary-loss and gradient sums matched algebraically and numerically. Zero fitting, optimizer updates or environment steps were used.

Both native components reduced the no-edge WAIT margin in all twelve batches. Participation effects ranged from −2.372 to −0.059, while conditional-side effects ranged from −3.686 to −0.466. Thus directional learning contributes to the measured interference, but participation learning also contributes independently in this coordinate decomposition. Neither attribution is an intervention removing that component.

The earlier entry_side_ppo study lacked the direct-close input path and auxiliary feedback and failed direction itself. A new factorized-head comparison on the now-direction-capable local actor therefore asks a different question. Keep the input path, actor backbone, losses and costs fixed and change only the joint probability parameterization. The implementation must feed transformed joint logits to the existing auxiliary hook, with the chain rule verified. Shared hidden parameters and joint categorical argmax still couple decisions, so a successful comparison cannot be assumed.

Internal verification checked all six anchors and twelve saved gradient arrays. No separate independent review is claimed. The [registered local-head comparison](../local_factor_head/plan.md) is the resulting bounded task. Its result must retain the original direction, abstention and economic gates.

[Scope](plan.md) · [Exact effects](results.json) · [Implementation](check.py)
