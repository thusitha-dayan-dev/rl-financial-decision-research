# Generated CLOSE learning result — v186

Status: COMPLETE. Independent saved-result review passed. [Review receipt](result_review/receipt.json).

The saved preregistered classification is **CLOSE_LEARNABILITY_SUPPORTED_IN_THIS_FIXTURE_AT_THIS_BUDGET**. All three signal seeds pass in deterministic and sampled evaluation. No criteria were changed. [Result](run/result.json), [protocol](../version4.179_close_learning_design/protocol.md), [numeric tables](result_review/tables.json).

## What the policies learned

| Seed | Mode | Initial mean net | Final mean net | Close before adverse move | Continue favorable move | Gap captured |
|---|---|---:|---:|---:|---:|---:|
| 42 | deterministic | -0.0618 | 27.1190 | 100.00% | 100.00% | 100.00% |
| 42 | sampled | 9.0364 | 27.1199 | 100.00% | 100.00% | 100.01% |
| 43 | deterministic | 6.3736 | 27.1190 | 100.00% | 100.00% | 100.00% |
| 43 | sampled | 9.5515 | 27.1217 | 100.00% | 100.00% | 100.02% |
| 44 | deterministic | 6.3447 | 27.1190 | 100.00% | 100.00% | 100.00% |
| 44 | sampled | 8.4747 | 27.0053 | 100.00% | 99.22% | 99.21% |

All values are per generated episode with its own 10,000-unit starting account, including the paid entry, modeled fees/friction and signed funding. They are not compounded returns or a BTC backtest. Each evaluation has 256 episodes, 128 adverse and 128 favorable. The task supplies a clean directional continuation cue at a known point before the event, with short fixed episodes; it does not require discovering that cue in noisy market history.

Blind always-close earns 12.7197 units/episode; never-close earns -0.0618; the causal visible rule earns 27.1190. The learned signal policies capture 99.21–100.02% of the 14.3992-unit advantage over the better blind reference. Tiny capture above 100% reflects close timing and signed-funding differences relative to the fixed rule; that rule is a reference, not a proved optimal bound.

Null policies have balanced early-decision accuracy 49.61–50.00%. Their final mean net is 12.4154–12.7222 and remains under the original null ceiling. Positive null net is expected from the favorable preamble and blind closing; it does not demonstrate prediction. The signal policy’s incremental advantage over this blind behavior is the relevant evidence.

Signal maximum episode drawdown is approximately 0.00241%, below the registered 1% ceiling. This is a maximum within individual reset episodes, not a long-running strategy drawdown. Fees and funding totals in the tables cover 256 episodes, not one trade.

## Completion and verification scope

Six cells reached exactly 262,144 learned transitions and 16 updates each, with 1,280 actual Adam steps per cell. All H/D training support counts exceed 6,000. The complete study includes 18 reference passes, 36 policy passes (24 unique plus 12 fresh reload repeats), and 42 action replays: 102 jobs including six retained references. Twelve initial/final model-normalizer pairs were saved. [Completion](run/completion.json).

The final job completed at approximately 04:28:26 Asia/Colombo on October 28, about 86 minutes after launch including a 20-minute cooling interval. A host process check found no remaining v186 Python controller/worker. [Process observation](result_review/process_observation.json). Independent verification reproduced the classification, all job identities, literal accounting for 122,880 settlements, repeats and original gates. No additional model inference, environment replay or training is required.

The final independent receipt must be read for exact verification coverage. Saved pair and execution hashes authenticate runtime assertions; without model reload they do not independently establish tensor contents, RNG isolation or frozen-weight behavior. No such extra replay is performed here.

## Scientific decision

The fixed custom PPO recipe can learn this short, supplied CLOSE/continue mapping at this budget. A claim that this implementation is universally incapable of learning useful actions is inconsistent with this result. It does not establish that all optimizer code is flawless, that 262,144 steps suffices for BTC learning, or that missing CLOSE control caused the previous market losses.

Prior v174 negative market gates and v96 failed forecast transfer remain unchanged. This result warrants the pass branch of the existing [forward plan](forward_plan.md): identify a specific observable native post-entry continuation-value hypothesis before spending on a market-information screen. That screen must distinguish incremental exit improvement from positive whole-trade economics and account for prior v17/v71 results. If no nonredundant causal hypothesis can be named, reject that next test.

Do not launch another PPO fit, expand to seven actions, rewrite PPO, retune stops/cooldown, access protected data or place orders on this result. The next scientific task, if justified, is the narrow development-only exit-information comparison; its execution is not authorized by this report.
