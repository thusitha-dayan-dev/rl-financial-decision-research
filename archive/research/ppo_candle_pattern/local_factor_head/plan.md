# Factor the local actor probabilities, preserve the learning objective

## Evidence and nonredundant question

The earlier entry_side_ppo failed direction and remained all-WAIT. It used the recurrent representation without direct closes and had no auxiliary cash loss. The local-only categorical actor now reliably learns direction, but does not learn abstention even on fit inputs. The saved participation_design decomposition found both native participation and conditional-side contributions reduce the no-edge WAIT margin in all twelve batches. Thus factorization addresses a measured source of cross-talk, but cannot eliminate the entire participation problem.

Test one probability parameterization change on the same local-only actor. Let raw affine rows be w,e,s and define p=sigmoid(e-w+log(2)), q=sigmoid(s). Joint probabilities remain WAIT=1-p, LONG=pq, SHORT=p(1-q). Keep joint categorical sampling, joint argmax evaluation, joint entropy and the complete PPO objective. Gate and side still share the hidden actor layers. Direction confidence can change joint argmax even if p is fixed. This is not a claim of fully independent decisions or gradients.

Convert native LONG/SHORT row weights to their mean and difference, preserving the WAIT row. The native entry log-odds contain an additional log(cosh(side/2)); the treatment omits that term. All pre-conversion parameters match the retained control. Both local actors have zero direct coefficients and zero biases at initialization, so all initial first-action probabilities should match uniform within float32 tolerance. First rollout equality is descriptive, not required. Parameter count and backbone stay unchanged. The function class and gradient geometry change, so this does not isolate an optimizer defect.

## Correct auxiliary route

The original cash-feedback hook assumes its input is joint categorical logits. It must see the transformed joint log probabilities, never the raw w/e/s rows. Implement the action_net forward to return those transformed logits, preserving parameter names and native distribution handling. Test joint likelihood, entropy, soft-target cross entropy and gradients against the equivalent binary-participation plus weighted conditional-side equations. Both arms retain softmax(cash/10 USDT) targets and unit auxiliary weight, with the same valid first-row denominator. No labels or future inputs enter inference.

## Fixed execution and decision

Reuse three local-only categorical endpoints as controls. Exactly three new CUDA fits, seeds 42/43/44, 32,768 transitions and 64 updates each, total 98,304. Same 64-background fit bank, sampler, PPO settings, critic, direct inputs, normalization, rewards and costs. No automatic retries, extensions or elapsed-time fit cutoff. Stop on nonfinite/integrity failure, preserve evidence. No cooling per user instruction.

Fresh banks 202611123/124/125, dates 2059/2060/2061 January 1, 24 backgrounds each. Six final policies, three banks, signal/null, base/stress, 6,912 episodes. Reuse unchanged raw-close neighbour reference. Record fit first-action probabilities and optional midpoint checkpoint without selecting it. Gate per bank and cost remains at least 75% fully correct trade groups, at least 75% fully abstained no-edge groups, positive signal net and nonpositive null net. Require all banks in all three seeds for consistent synthetic success. Partial success, all-WAIT and all-entry remain failures of the full gate. No BTC transfer or additional fit follows automatically.

User has standing authority for evidence-supported action-problem follow-ups and approved this design task. Proceed after algebraic implementation checks pass. Preserve all predecessor models, failed gates and original sources.
