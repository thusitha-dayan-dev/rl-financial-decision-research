# Paired bounded-minus-unbounded results

All values are fixed-notional bps/opportunity except MSE (bps squared). Negative MSE delta is improvement; positive net delta is improvement. TRAIN-only exploratory data.

| Hours | Fold | Control | MSE delta | Old/new threshold | Old/new trades | Net1 delta | Net5 delta | Bounded trades on clipped rows |
|---:|---:|---|---:|---|---|---:|---:|---:|
| 1 | 1 | ridge | 0.2600 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 1 | 1 | ridge_shuffled | 5.7750 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 1 | 2 | ridge | -6.5171 | 40.0/40.0 | 3/3 | -0.0309 | -0.0309 | 1 |
| 1 | 2 | ridge_shuffled | -0.4921 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 1 | 3 | ridge | -16.8002 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 1 | 3 | ridge_shuffled | 0.8045 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 4 | 1 | ridge | 78.8823 | 20.0/20.0 | 565/551 | -0.7615 | -0.6712 | 12 |
| 4 | 1 | ridge_shuffled | 2.9895 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 4 | 2 | ridge | -28.6776 | 80.0/80.0 | 13/8 | 0.3937 | 0.4259 | 2 |
| 4 | 2 | ridge_shuffled | 1.1633 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 4 | 3 | ridge | -62.8769 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 4 | 3 | ridge_shuffled | 20.1685 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 12 | 1 | ridge | -731.6828 | 0.0/10.0 | 415/359 | 0.5933 | 1.6740 | 6 |
| 12 | 1 | ridge_shuffled | -52.4332 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 12 | 2 | ridge | 150.1157 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 12 | 2 | ridge_shuffled | -40.5791 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 12 | 3 | ridge | -40.1439 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
| 12 | 3 | ridge_shuffled | -88.9689 | None/None | 0/0 | 0.0000 | 0.0000 | 0 |
