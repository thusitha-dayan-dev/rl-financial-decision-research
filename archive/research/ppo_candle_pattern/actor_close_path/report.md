# Direct past-close access improves direction, while abstention still fails

Completed on 10 November 2026. All three new GPU fits reached 32,768 transitions and 64 updates. All six retained/new final policies completed the three new synthetic evaluation banks. **Zero of three treatment seeds passed the registered combined gate.** Direction improved in every seed and bank, but the policies continued entering nearly all no-edge charts.

| Actor | Correct trade-worthy groups | Correct no-edge abstention groups | Mean signal net, base / stress, USDT per episode | Banks passing both costs |
|---|---:|---:|---:|---:|
| Retained feedback PPO 42 | 0/37 | 0/35 | −8.89 / −15.40 | 0/3 |
| Retained feedback PPO 43 | 0/37 | 0/35 | −8.89 / −15.40 | 0/3 |
| Retained feedback PPO 44 | 0/37 | 0/35 | −8.87 / −15.32 | 0/3 |
| Direct closes 42 | 37/37 | 0/35 | +17.69 / +11.26 | 0/3 |
| Direct closes 43 | 37/37 | 1/35 | +17.75 / +11.36 | 0/3 |
| Direct closes 44 | 37/37 | 1/35 | +17.75 / +11.36 | 0/3 |
| Fixed raw-close neighbour reference | 37/37 | 34/35 | +21.82 / +18.40 | 3/3 |

Counts pool three banks for display. Each group contains four charts with mirrored directions. A group counts as correct only when every chart has the appropriate first action. The fixed 75% direction and 75% abstention requirements were applied separately to every bank at each cost. Positive average signal cash cannot override the abstention failure. Null cash remained negative for all three treatments, approximately −8.8 base and −15.2 stress per episode. Signal and null share the same inputs before the first action. Null results do not establish that the actor can detect an unpredictable removal of the future payoff.

![Comparison](comparison.png)

## What changed and what this resolves

Both arms are the earlier **PPO with auxiliary branch-cash feedback**, rather than ordinary PPO alone. The auxiliary training target uses retrospective simulator cash for WAIT, LONG and SHORT with a fixed WAIT suffix, through the same soft-target objective as the retained controls. No future cash or correct-action target is supplied at inference. The existing signed causal past-candle cue remains in both arms.

The treatment preserves the learned extractor and LSTM. It adds eight known relevant completed candle log closes, in percentage units, to the first actor MLP alongside the LSTM output. Its 1,024 new coefficients start at zero. Every shared initial tensor and the first sampled rollout match the retained paired control. Targets, rewards, costs, sampling and fit budget remain fixed. This changes access, scale and parameterization together, so it does not separately identify which of those components produces the improvement.

The previous layer probes only showed that direction was easier to read before the actor LSTM. This intervention now shows that the trained PPO actor can use a direct causal candle pathway to switch LONG/SHORT correctly on fresh backgrounds under the existing feedback objective. The general statement that this system cannot learn any pattern is therefore too broad.

The user's upstream concern remains important. This path bypasses both feature compression and recurrence for the selected inputs. Success on direction does not identify a unique LSTM defect. The continued failure to abstain also shows that making these inputs directly accessible is insufficient for the full decision. It does not yet establish whether the remaining limitation is fitting, nonlinear representation, generalization or the auxiliary target/optimization interaction.

## Frozen pathway check

After training, zeroing only the added connection at identical reset observations reduced fully correct trade groups from 37/37 to **1/37, 5/37 and 12/37** for seeds 42, 43 and 44. First actions changed on 140/288, 138/288 and 116/288 charts. Restoring the connection restored all original actions and model weight digests exactly in the diagnostic.

This demonstrates dependence of these trained decisions on the added path. The ablation creates an input-path disruption in the trained model, so it does not measure the isolated training effect of the LSTM or prove the other learned features contain no usable information. The ablation measured first decisions, without new fits or full economic replay.

## Completed work and verification

- Three fresh fits and three retained controls, with six final endpoints and twelve intermediate/final model-normalizer pairs checked against their receipts.
- 6,912 full policy evaluation episodes across three fresh banks, signal/null and base/stress. Runtime checks verified reward arithmetic, frozen model identities, scaler hashes and agreement of first-action probes with native evaluation.
- Saved-only readout reconstructed group correctness, economic gates and displayed summaries from saved actions, branch-cash arrays and evaluation aggregates. It does not independently reconstruct every economic trajectory from raw trace arrays.
- Ablation completed and original in-memory weights/actions restored. No model checkpoint was overwritten.
- Baseline root document bytes preserved under `baseline/` and checked against their mapping before updating the current root documents.

Review scope is internal source inspection and executable verification. No separate independent reviewer is claimed. The plan did not require one. These fixtures have short episodes and deliberately planted patterns with known relevant inputs. The economic results are synthetic, and establish neither a BTC improvement nor the main cause of historical BTC losses.

## Current decision

Close this comparison with **direction improved, abstention unresolved, overall gate failed**. Preserve all prior negative market gates. Do not start a BTC fit with this change or repeat a direction-only experiment.

The next focused question is why the new actor still trades on both-losing charts. First compare its fit-bank versus fresh-bank WAIT margins and the existing soft cash targets, using frozen models and saved fit targets. That separates failure to fit abstention from failure to generalize it before choosing another training intervention. No follow-up fit was launched as part of this completion.

[Fixed plan](plan.md) · [Implementation](policy.py) · [Results](results.json) · [Summary](summary.json) · [Saved readout](readout.py) · [Frozen pathway results](ablation.json)
