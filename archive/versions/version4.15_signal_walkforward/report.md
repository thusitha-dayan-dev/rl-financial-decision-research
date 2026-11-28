# v4.15 current-data signal walk-forward

TRAIN-only exploratory diagnostic; no validation/test performance accessed.
Native exits and historical funding; fixed models, zero threshold, no sweeps.

| Arm | Fold 1 net % | Fold 2 net % | Fold 3 net % | Compounded % | Trades |
|---|---:|---:|---:|---:|---:|
| flat | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 |
| always_long | -12.8510 | -16.9417 | -10.7379 | -35.3881 | 792 |
| always_short | -7.5679 | -14.1282 | -19.1334 | -35.8137 | 790 |
| ridge | -10.7233 | -9.1953 | -7.2085 | -24.7763 | 740 |
| ridge_shuffled | -14.6032 | -14.7518 | -9.3369 | -33.9980 | 687 |
| tree | -13.4785 | -13.6632 | -12.3165 | -34.5005 | 685 |
| tree_shuffled | -16.4837 | -20.0637 | -15.4954 | -43.5848 | 705 |

## Frozen screen

{
  "ridge": false,
  "tree": false
}

A passed screen would justify further confirmation, not live trading. Failure
rejects only these fixed recipes under the modeled costs, not every possible signal.
Compounded returns multiply fold returns; capital is reset to $10,000 and any
open trade is settled at each fold boundary. This is not an uninterrupted backtest.
Each fold uses only labels whose BOTH native exits are strictly earlier than
the fold start. OOF label scoring excludes outcomes after that fold end.
The whole TRAIN history has been used in previous research. Overlapping labels
and one permutation control per fold do not supply statistical significance.
Features are current-bar 60 market inputs, without the PPO recurrent history.
Always-long/short controls enter only when eligible and use native exits.
Fees, spread, slippage and funding are already in net returns. Reported slippage
is included in gross PnL after execution and must not be subtracted twice.
Detailed per-fold drawdown, costs, trades and candidate scores are in results.json.
Elapsed seconds: 67.9
