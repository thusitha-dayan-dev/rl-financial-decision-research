# Fresh synthetic confirmation of a frozen participation cutoff

**PASS under the criteria registered before new inputs were generated: all three seeds, all three banks.** Fit-derived cutoffs improve WAIT participation on fresh amplitudes of the same synthetic fixture family while retaining every profitable ENTER pair. No actor was trained or modified.

| Seed | Frozen cutoff | Gap WAIT /36, native → frozen | All WAIT /108, native → frozen | Profitable ENTER /108, native → frozen |
|---|---:|---:|---:|---:|
| 42 | 0.6672044811 | 0 → 32 | 56 → 104 | 108 → 108 |
| 43 | 0.6750150683 | 0 → 32 | 56 → 104 | 108 → 108 |
| 44 | 0.6713063256 | 0 → 32 | 56 → 104 | 108 → 108 |

Every pair requires correct classification of both mirrored candle orders. The three seeds have equal aggregate counts, not identical scores or independent chart sets. Each is tested on the same 216 new pairs (432 input rows). These are new amplitudes, not new pattern families or market regimes.

The rule was fixed in [registration.json](output/registration.json) before new input generation and inference: take the midpoint in logit space between maximum fit WAIT and minimum fit ENTER, then convert to score space. The 0.50 control and frozen cutoff act on exactly the same saved score arrays. New PCG64 seeds were 2026111021–23; no replacements or cutoff adjustments were made.

| New bank | Native gap WAIT /12 | Frozen gap WAIT /12 | Native all WAIT /36 | Frozen all WAIT /36 | Profitable ENTER /36, both rules |
|---|---:|---:|---:|---:|---:|
| 2026111021 | 0 | 11 | 20 | 35 | 36 |
| 2026111022 | 0 | 12 | 17 | 36 | 36 |
| 2026111023 | 0 | 9 | 19 | 33 | 36 |

These pair counts hold for each model seed. The third bank reaches the registered gap floor exactly (9/12), not with a large margin. Four pooled gap pairs remain incorrect. All seeds satisfy the required strict pooled gap improvement, at least 9/12 gap WAIT and 27/36 all WAIT per bank, and preservation of native profitable ENTER with at least 27/36 per bank. Full six-stratum and individual-row counts are in [results.json](results.json).

![Fresh comparison](comparison.png)

## Meaning and scope

The previous diagnostic showed separable fit scores and retrospective threshold gains. This study adds prospective confirmation of the frozen rule on newly generated inputs. For these synthetic actors, converting a learned score to the binary participation decision was a remediable part of premature entry. Thus the earlier native failure cannot be summarized as complete inability to represent the fixture's WAIT/ENTER distinction.

This is a correction to the decision rule, not proof that training learned calibrated economic probabilities or fixed its underlying soft-target optimization. The actors are supervised continuations derived from the synthetic PPO study. This check does not establish end-to-end PPO success, LONG versus SHORT correctness, recurrent rollout behavior, realized returns, BTC applicability, or the cause of market losses. The target boundary is an unusually sharp, artificial 2.50% threshold. Inputs were deliberately stratified around it, so percentages are not estimates of market frequency. Three related seeds and three draws from one fixture family are not independent market evidence.

Original coverage and previous market gates remain unchanged. There is no production threshold change or universal recommendation to use 0.67.

## Completed-work ledger and next decision

- Completed: 3 frozen actor loads; exact parity on 768 saved fit rows; 1,296 new inference rows; immutable cutoff registration; all nine seed/bank comparisons and figure. Zero fits, optimizer steps and environment transitions.
- Integrity: verified predecessor inventories, exact root backups, model/input/source hashes before/after, no duplicate input against the listed earlier fit/evaluation/sweep/grid inputs or new banks, float32 class preservation and mirrored ordering. Actor tensors were checked unchanged in memory. Saved-only scoring checks reproduced cutoffs, denominators and pass criteria. Internal verification only; no independent review claimed.
- Remaining question: does the improved binary gate retain correct LONG/SHORT selection and improve costs-after execution when used as the actual action rule? That needs one fixed synthetic action/economics verification with the cutoff unchanged, rather than more threshold tuning or another fit. No such run or market promotion was started here.
- Files: [Plan](plan.md), [run](run.py), [completion](output/completion.json), [saved readout](readout.py), [verification](verification.json). Root predecessors are preserved under baseline/ with their original hashes.
