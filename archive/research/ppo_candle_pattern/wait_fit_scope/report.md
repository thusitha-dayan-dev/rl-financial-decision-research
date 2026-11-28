# WAIT succeeds on fit charts and fails to transfer

Completed 10 November 2026. The final direct-close PPO actors correctly chose WAIT on **108/108 both-losing fit charts in every seed**, and chose the profitable side on **148/148 trade-worthy fit charts**. On the three already-consumed fresh banks, WAIT correctness fell to 2/140, 4/140 and 4/140. Correct direction remained 148/148 for every seed. Thus this is a fit-to-fresh abstention gap, not a complete inability to fit the WAIT action.

| Seed | Fit WAIT probability, both-losing | Fresh WAIT probability, both-losing | Fit complete skip groups | Fresh complete skip groups |
|---|---:|---:|---:|---:|
| 42 | 60.09% | 16.36% | 27/27 | 0/35 |
| 43 | 64.02% | 20.08% | 27/27 | 1/35 |
| 44 | 64.54% | 18.01% | 27/27 | 1/35 |

The saved auxiliary soft target assigns approximately 54.86% probability to WAIT on both-losing charts in both fit and fresh banks. Its argmax agrees exactly with the best saved branch-cash action. This rules out a reversed WAIT target in these rows. It does not prove that every combined PPO/auxiliary optimizer update follows that target or that the auxiliary objective is optimal.

![Fit and fresh WAIT decisions](wait_transfer.png)

## Additional context sensitivity check

Using frozen actor inputs, we replaced the recurrent component by either the mean over all fit states or the mean over all fresh states, without selecting donors by cash outcomes. Each row kept its own eight direct candle closes. Both replacements preserved 37/37 correct trade-worthy groups on fit and fresh charts for every seed. Both eliminated correct full skip groups on fit charts, producing 0/27, and failed to rescue fresh skip groups, producing 0/35.

This rules out the tested simple correction of a global recurrent offset. The fit actor needs row-specific recurrent contributions for its learned WAIT decisions. Those contributions fail to transfer on these banks. This is consistent with dependence on fit-background details, but the hidden-state intervention does not by itself prove which raw features cause it. Constant hidden vectors can be outside the learned joint distribution. No unique LSTM bug is established.

## Verification and scope

The primary diagnostic used 1,632 frozen first-observation decisions. The context diagnostic used another 1,632 native decisions and 3,264 actor-only interventions. Both used zero environment steps and zero fitting. Generated charts reproduce the existing banks, with fit closes/group identity checked against the saved reference. Fresh actions and later captured native probabilities matched the previous saved results exactly. Model identities and scaler hashes remained unchanged. Saved-only arithmetic reconstructed means, targets, class/group counts and probabilities. Review is internal, with no separate independent review claimed.

Earlier action, economic and market gates remain unchanged. Fit classification is not a new full-episode economic evaluation. The direct-close study still has zero full-gate passes.

## Next decision

Under the user's standing approval, test one bounded synthetic treatment which removes the row-specific recurrent contribution from the actor's first layer during fitting, leaving its direct eight-close pathway, critic, losses, cash targets, costs, sampler and budget unchanged. The goal is to force the actor to learn the selective action from these known relevant inputs instead of relying on the full background representation. Compare three seeds against retained direct-close controls on three fixed fresh banks. This changes actor access and gradient flow and cannot isolate memorization as the sole mechanism. Preserve the same combined direction/abstention/economic gate. No BTC change follows automatically.

[Primary plan](plan.md) · [Context plan](context_plan.md) · [Saved summary](summary.json) · [Readout](readout.py)
