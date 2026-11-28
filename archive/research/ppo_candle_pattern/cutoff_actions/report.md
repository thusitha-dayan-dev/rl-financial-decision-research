# Frozen cutoff with actual first-request actions: MIXED

Two seeds (43, 44) passed the preregistered full-action/economics criteria on all three new synthetic banks. Seed 42 failed: its direction output selected SHORT on every entered chart, including LONG opportunities. The fixed cutoff improved WAIT and reduced costs for all seeds but did not fix this directional failure. The earlier binary-participation PASS remains valid at its narrower scope.

| Seed | Correct WAIT groups /41 | Correct profitable groups /31 | Mean base net, native → frozen (USDT) | Mean stress net, native → frozen (USDT) | Full-action gate |
|---|---:|---:|---:|---:|---|
| 42 | 40 | 0 | -4.5079 → -3.9521 | -7.8078 → -6.8452 | FAIL |
| 43 | 40 | 31 | +17.5494 → +18.1043 | +14.2647 → +15.2245 | PASS |
| 44 | 40 | 31 | +17.6110 → +18.1043 | +14.3711 → +15.2245 | PASS |

Each group contains both mirrored candle orders, with duplicated past inputs for balanced null future signs; all four actions must be correct. Zero correct groups for seed 42 does not mean every individual trade is wrong: always-SHORT gets the SHORT member right and LONG member wrong. All means are per independent 10,000-USDT, three-step synthetic episode, including WAIT episodes. They are not a compounded portfolio return or per-trade means. The three banks each contain 96 charts and are equally weighted. All profitable correctly entered native decisions were preserved by the cutoff in all seeds/banks.

| Bank | WAIT groups, frozen | Profitable groups, seeds 43/44 | Profitable groups, seed 42 |
|---|---:|---:|---:|
| 2026111031 | 13/14 | 10/10 | 0/10 |
| 2026111032 | 14/14 | 10/10 | 0/10 |
| 2026111033 | 13/13 | 11/11 | 0/11 |

Null futures have identical causal inputs but balanced, uninformative direction. Frozen null means were -3.9521/-6.8452 USDT (base/stress) for seed 42 and -3.9468/-6.8268 for seeds 43/44. This helps distinguish exploiting the fixture's directional cue from positive cash generation regardless of cue. Base/stress signal means for seeds 43/44 were positive in every bank; seed 42 was negative in every bank.

## Action semantics and the weak directional margin

The primary control is the preceding diagnostic's hierarchical rule: enter above 0.50, then choose LONG if the side logit is nonnegative and SHORT otherwise. Treatment changes only that entry cutoff to the previously frozen per-seed value. This control is not the original categorical joint argmax. For clarity, the original factorized joint argmax was evaluated separately: pooled base/stress net is -3.9521/-6.8452 for seed 42 and +17.9810/+15.0111 for seeds 43/44. Hence the frozen cutoff gain over categorical argmax is much smaller than the gain over the 0.50 hierarchical control.

The conditional direction output is almost a tie. Across the three banks, side logits are approximately -0.000155 to -0.000024 for seed 42; -0.000086 to +0.000082 for seed 43; -0.000041 to +0.000058 for seed 44. Conditional LONG probabilities are therefore extremely close to 0.50 (within about 0.00004). Deterministic sign choices succeed for seeds 43/44, but this is not strong directional probability separation or evidence that sampled actions would retain the same returns. No noisy/sampled robustness experiment was run.

The most recent supervised continuations optimize the participation gate `raw_enter - raw_wait + log(2)` only. The side logit is not a direct target of that BCE loss; shared actor features and optimizer effects can still change it. That code fact explains why a participation improvement cannot be assumed to repair direction. It does not identify when or why seed 42's directional distinction was lost.

![Native synthetic cash comparison](comparison.png)

## Execution, validation and limits

Used the original `flip_or_wait.mixed` generator with fixed, new seeds and dates, 24 unstratified background groups per bank. Unlike the previous classifier-only stratified banks, these are complete original fixture episodes. Predictions use only the eight completed candle inputs. Signal/null have exactly identical features. First requests were saved before native branch economics; the subsequent two requests are WAIT, with the original next-close delay and forced mandate settlement. All WAIT/LONG/SHORT branches were executed once and their outcomes shared by policies. No adaptive repeated policy calls or long recurrent trading rollout is implied.

Native execution includes fees, spread and slippage, with stress doubling spread/slippage; fixture funding is zero. Recorded slippage is already inside executed gross and is not subtracted a second time. Saved ledger gross-fees-funding reconciles to terminal equity change; step log-equity rewards, direction, entry timing, HOLD=0 and branch counts were checked. The cash/equity tolerance is the predecessor's 0.005 USDT due to float32 accounting, not exact decimal equality.

The first attempt hit a JSON serialization error after two branch episodes (6 steps). Its source, registration, choices and partial output remain under `output/`. The correction only converts NumPy scalars when writing trade ledgers and writes to `completed/`. The repeated first-bank input choices match exactly. Completed work is 3,456 branch episodes / 10,368 steps; total including failed work is 10,374 steps, zero fits and optimizer updates. See [serialization note](serialization_note.md). No automatic retry loop, training, cooling or production changes occurred.

Internal verification checks saved arrays, full trade ledgers, immutable source/model identities, actor score parity on the previous bank, and unchanged actor tensors. No independent review claimed. This remains a simple synthetic family with large engineered future moves, short mandates and zero funding; it does not establish BTC profitability or explain BTC losses.

## Completed-work ledger and next decision

Complete: all 3 actors, 3 new banks, signal/null, base/stress, all three first-request branches; original hierarchical and categorical references; frozen threshold treatment; saved-accounting verification and chart. Result is MIXED, never a three-seed action-learning PASS.

The highest-value remaining question is the side-output failure: locate in the already saved checkpoints whether seed 42 had directional separation before the participation-only continuations, and whether those continuations weakened it in all seeds. This can be investigated without new training or threshold tuning. Do not promote the cutoff to BTC or start another fit from this result. Earlier binary PASS and historical market negative gates remain intact.

[Plan](plan.md) · [Registration](completed/registration.json) · [Results and all banks](results.json) · [Completion](completed/completion.json) · [Saved-only verifier](readout.py) · [Verification](verification.json)
