# v4.16 causal context comparison

Fixed TRAIN-only follow-up to v4.15; native exits and actual portfolio replay.
History lags: 1, 4, 16, 48 bars. Risk context: current raw ATR/close.
Same labels, folds, model recipes, threshold, costs and shuffled permutations.

| Arm | Fold 1 net % | Fold 2 net % | Fold 3 net % | Trades | Screen |
|---|---:|---:|---:|---:|---|
| current60_ridge | -10.7233 | -9.1953 | -7.2085 | 740 | False |
| current60_tree | -13.4785 | -13.6632 | -12.3165 | 685 | False |
| risk61_ridge | -2.7922 | -15.1829 | -6.5239 | 746 | False |
| risk61_tree | -9.7098 | -13.1387 | -10.1074 | 661 | False |
| history300_ridge | -11.8420 | -10.1823 | -13.6059 | 763 | False |
| history300_tree | -11.4356 | -9.0237 | -8.7657 | 703 | False |
| combined301_ridge | -3.9580 | -12.8986 | -12.4886 | 760 | False |
| combined301_tree | -8.3629 | -13.1077 | -4.3303 | 696 | False |

## Interpretation constraints

Screen: positive in all three folds, >=20 trades each, compound return above
the corresponding shuffled control. Less loss alone does not pass.
Per-fold baseline deltas, shuffled results, costs and drawdown are in results.json.
Flat cash and always-long/short controls remain exactly those of v4.15.
Fold capital resets to $10,000; compounds describe stitched segments, not
an uninterrupted strategy. No validation/test performance is consumed.
This TRAIN history has been repeatedly researched. Six recipes and a single
permutation each are exploratory evidence, not a statistical profit claim.
Four lag snapshots do not replicate an LSTM or all possible useful history.
Execution slippage is already in PnL; do not subtract it twice.
Elapsed seconds: 116.5
