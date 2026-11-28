# Fixed365-day versus expanding-history Tree60

TRAIN only; constant-notional summed bps, not account returns. 5bps taker fees and funding included.

| Horizon | Fold | Arm | Margin | Trades | Net1 | Net5 | Gross MSE | Funding MSE | Net MSE |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1h | 1 | baseline | 80.0 | 8 | 562.6452 | 498.3816 | 5697.6665 | 0.0615 | 5699.2072 |
| 1h | 1 | recent | HOLD | 0 | 0.0000 | 0.0000 | 5756.1308 | 0.0618 | 5757.3548 |
| 1h | 2 | baseline | 20.0 | 40 | 1097.1895 | 777.1082 | 2840.4776 | 0.1446 | 2841.1897 |
| 1h | 2 | recent | HOLD | 0 | 0.0000 | 0.0000 | 2864.6291 | 0.1199 | 2866.0058 |
| 1h | 3 | baseline | HOLD | 0 | 0.0000 | 0.0000 | 1655.9452 | 0.0681 | 1656.1674 |
| 1h | 3 | recent | HOLD | 0 | 0.0000 | 0.0000 | 1668.3114 | 0.0346 | 1668.7423 |
| 4h | 1 | baseline | HOLD | 0 | 0.0000 | 0.0000 | 20512.2085 | 0.2656 | 20528.4400 |
| 4h | 1 | recent | 20.0 | 162 | -5091.2268 | -6386.5841 | 20797.9840 | 0.2738 | 20809.7107 |
| 4h | 2 | baseline | 20.0 | 41 | 1373.8863 | 1046.1033 | 11159.4539 | 0.9447 | 11160.8857 |
| 4h | 2 | recent | HOLD | 0 | 0.0000 | 0.0000 | 11193.8314 | 0.5840 | 11202.6819 |
| 4h | 3 | baseline | 40.0 | 22 | 696.1825 | 520.2920 | 6236.5856 | 0.5398 | 6238.7852 |
| 4h | 3 | recent | HOLD | 0 | 0.0000 | 0.0000 | 6410.9503 | 0.1372 | 6415.0011 |

Both preregistered improvement screens fail. No validation/test follow-up or window search.
