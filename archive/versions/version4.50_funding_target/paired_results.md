# v4.50 funding contribution and cost-aware gate

54 new funding fits; 27 saved real gross pipelines reused. TRAIN only; exploratory.
1/4/12-hour horizons. Net units are fixed-notional bps/opportunity, not account returns.
Same actions at both costs: taker 5bps/leg, crossing 1bps base and 5bps stress, actual funding.
Funding sum is signed cost: positive paid, negative received. Net = gross - crossing - fees - funding.
Net MSE averages LONG and SHORT squared errors under 1bp crossing.
All thresholds selected on two earlier windows. Legacy gross thresholds and new net margins differ.
No live collection, protected holdout, PPO training or real trades.

## Pooled selected decisions

| Hours | Arm | Trades | LONG/SHORT | Net/op 1bp | Net/op 5bp | Net MSE | Funding MSE | Zero F MSE | Mean F MSE |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | cost_aware_gross | 0 | 0/0 | 0.000000 | 0.000000 | 3424.973844 | 0.088765 | 0.088765 | 0.112826 |
| 1 | learned_net | 0 | 0/0 | 0.000000 | 0.000000 | 3425.621471 | 0.128497 | 0.088765 | 0.112826 |
| 1 | funding_shuffle | 0 | 0/0 | 0.000000 | 0.000000 | 3424.700354 | 0.116005 | 0.088765 | 0.112826 |
| 4 | cost_aware_gross | 583 | 411/172 | -1.204584 | -2.453198 | 12745.843573 | 0.354468 | 0.354468 | 0.735199 |
| 4 | learned_net | 512 | 380/132 | -0.871687 | -1.967948 | 12748.058739 | 0.896935 | 0.354468 | 0.735199 |
| 4 | funding_shuffle | 504 | 363/141 | -0.800784 | -1.880037 | 12741.346146 | 0.703690 | 0.354468 | 0.735199 |
| 12 | cost_aware_gross | 152 | 129/23 | -5.479700 | -6.455080 | 39739.658305 | 1.733015 | 1.733015 | 5.168236 |
| 12 | learned_net | 155 | 132/23 | -5.340990 | -6.335714 | 39726.988299 | 6.476561 | 1.733015 | 5.168236 |
| 12 | funding_shuffle | 350 | 250/100 | -7.514769 | -9.761523 | 39665.970844 | 5.182674 | 1.733015 | 5.168236 |

## Every fold, including zero-net-margin diagnostic

| Hours | Fold | Arm | Selected margin | Crossing | Mode | Trades | L/S | Net/op | Gross sum | Fees sum | Crossing sum | Funding sum |
|---:|---:|---|---|---:|---|---:|---|---:|---:|---:|---:|---:|
| 1 | 1 | cost_aware_gross | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 1 | cost_aware_gross | None | 1.0 | zero | 1041 | 776/265 | -1.463008 | 5234.7395 | 10411.7684 | 2082.3537 | 27.8600 |
| 1 | 1 | cost_aware_gross | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 1 | cost_aware_gross | None | 5.0 | zero | 1041 | 776/265 | -3.135245 | 5234.7395 | 10411.7674 | 10411.7687 | 27.8600 |
| 1 | 1 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 1 | learned_net | None | 1.0 | zero | 1059 | 795/264 | -1.595953 | 4788.5486 | 10591.3557 | 2118.2712 | 28.3653 |
| 1 | 1 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 1 | learned_net | None | 5.0 | zero | 1059 | 795/264 | -3.297034 | 4788.5486 | 10591.3548 | 10591.3560 | 28.3653 |
| 1 | 1 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 1 | funding_shuffle | None | 1.0 | zero | 1020 | 749/271 | -1.572390 | 4433.6136 | 10201.3557 | 2040.2712 | 24.0589 |
| 1 | 1 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 1 | funding_shuffle | None | 5.0 | zero | 1020 | 749/271 | -3.210832 | 4433.6136 | 10201.3548 | 10201.3559 | 24.0589 |
| 1 | 2 | cost_aware_gross | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 2 | cost_aware_gross | None | 1.0 | zero | 740 | 314/426 | -1.172282 | 3019.6296 | 7400.2937 | 1480.0588 | -21.5873 |
| 1 | 2 | cost_aware_gross | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 2 | cost_aware_gross | None | 5.0 | zero | 740 | 314/426 | -2.360845 | 3019.6296 | 7400.2931 | 7400.2939 | -21.5873 |
| 1 | 2 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 2 | learned_net | None | 1.0 | zero | 729 | 298/431 | -1.240203 | 2547.3147 | 7290.1421 | 1458.0285 | -23.4033 |
| 1 | 2 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 2 | learned_net | None | 5.0 | zero | 729 | 298/431 | -2.411075 | 2547.3147 | 7290.1416 | 7290.1423 | -23.4033 |
| 1 | 2 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 2 | funding_shuffle | None | 1.0 | zero | 748 | 296/452 | -1.226860 | 2840.1523 | 7480.5181 | 1496.1036 | -25.4773 |
| 1 | 2 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 2 | funding_shuffle | None | 5.0 | zero | 748 | 296/452 | -2.428309 | 2840.1523 | 7480.5175 | 7480.5182 | -25.4773 |
| 1 | 3 | cost_aware_gross | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 3 | cost_aware_gross | None | 1.0 | zero | 563 | 216/347 | -1.178022 | 880.9028 | 5630.5220 | 1126.1044 | -2.1048 |
| 1 | 3 | cost_aware_gross | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 3 | cost_aware_gross | None | 5.0 | zero | 563 | 216/347 | -2.081435 | 880.9028 | 5630.5218 | 5630.5220 | -2.1048 |
| 1 | 3 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 3 | learned_net | None | 1.0 | zero | 561 | 201/360 | -1.178389 | 853.2651 | 5610.6153 | 1122.1231 | -4.0243 |
| 1 | 3 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 3 | learned_net | None | 5.0 | zero | 561 | 201/360 | -2.078608 | 853.2651 | 5610.6152 | 5610.6154 | -4.0243 |
| 1 | 3 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 3 | funding_shuffle | None | 1.0 | zero | 570 | 207/363 | -1.228253 | 712.2294 | 5700.6486 | 1140.1297 | -4.4784 |
| 1 | 3 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 1 | 3 | funding_shuffle | None | 5.0 | zero | 570 | 207/363 | -2.142918 | 712.2294 | 5700.6484 | 5700.6486 | -4.4784 |
| 4 | 1 | cost_aware_gross | 10.0 | 1.0 | selected | 512 | 377/135 | -3.080218 | 2378.3113 | 5119.7135 | 1023.9427 | 69.5263 |
| 4 | 1 | cost_aware_gross | 10.0 | 1.0 | zero | 815 | 579/236 | -4.161329 | 4687.2586 | 8148.5868 | 1629.7174 | 89.8089 |
| 4 | 1 | cost_aware_gross | 10.0 | 5.0 | selected | 512 | 377/135 | -6.369993 | 2378.3113 | 5119.7130 | 5119.7136 | 69.5263 |
| 4 | 1 | cost_aware_gross | 10.0 | 5.0 | zero | 815 | 579/236 | -9.397368 | 4687.2586 | 8148.5859 | 8148.5871 | 89.8089 |
| 4 | 1 | learned_net | 10.0 | 1.0 | selected | 512 | 380/132 | -2.615761 | 2956.3930 | 5119.5379 | 1023.9076 | 69.5697 |
| 4 | 1 | learned_net | 10.0 | 1.0 | zero | 819 | 589/230 | -3.818650 | 5165.4134 | 8189.0679 | 1637.8136 | 92.7509 |
| 4 | 1 | learned_net | 10.0 | 5.0 | selected | 512 | 380/132 | -5.905423 | 2956.3930 | 5119.5373 | 5119.5380 | 69.5697 |
| 4 | 1 | learned_net | 10.0 | 5.0 | zero | 819 | 589/230 | -9.080701 | 5165.4134 | 8189.0669 | 8189.0682 | 92.7509 |
| 4 | 1 | funding_shuffle | 10.0 | 1.0 | selected | 504 | 363/141 | -2.402995 | 3122.0034 | 5040.1141 | 1008.0229 | 65.5948 |
| 4 | 1 | funding_shuffle | 10.0 | 1.0 | zero | 806 | 554/252 | -4.203461 | 4519.0425 | 8059.1670 | 1611.8335 | 81.3514 |
| 4 | 1 | funding_shuffle | 10.0 | 5.0 | selected | 504 | 363/141 | -5.641622 | 3122.0034 | 5040.1135 | 5040.1143 | 65.5948 |
| 4 | 1 | funding_shuffle | 10.0 | 5.0 | zero | 806 | 554/252 | -9.382042 | 4519.0425 | 8059.1661 | 8059.1673 | 81.3514 |
| 4 | 2 | cost_aware_gross | 40.0 | 1.0 | selected | 71 | 34/37 | -0.534501 | 207.4397 | 711.3145 | 142.2629 | 19.3163 |
| 4 | 2 | cost_aware_gross | 40.0 | 1.0 | zero | 723 | 340/383 | -0.135456 | 8548.5002 | 7232.3912 | 1446.4783 | 38.2736 |
| 4 | 2 | cost_aware_gross | 40.0 | 5.0 | selected | 71 | 34/37 | -0.991571 | 207.4397 | 711.3145 | 711.3145 | 19.3163 |
| 4 | 2 | cost_aware_gross | 40.0 | 5.0 | zero | 723 | 340/383 | -4.782775 | 8548.5002 | 7232.3895 | 7232.3916 | 38.2736 |
| 4 | 2 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 2 | learned_net | None | 1.0 | zero | 706 | 323/383 | -0.875068 | 7415.6056 | 7062.2251 | 1412.4451 | 30.3949 |
| 4 | 2 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 2 | learned_net | None | 5.0 | zero | 706 | 323/383 | -5.413043 | 7415.6056 | 7062.2236 | 7062.2254 | 30.3949 |
| 4 | 2 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 2 | funding_shuffle | None | 1.0 | zero | 720 | 322/398 | -1.048160 | 7367.0479 | 7202.1858 | 1440.4372 | 29.3838 |
| 4 | 2 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 2 | funding_shuffle | None | 5.0 | zero | 720 | 322/398 | -5.676069 | 7367.0479 | 7202.1843 | 7202.1861 | 29.3838 |
| 4 | 3 | cost_aware_gross | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 3 | cost_aware_gross | None | 1.0 | zero | 719 | 341/378 | -4.954076 | 2481.2407 | 7191.4013 | 1438.2803 | 24.3378 |
| 4 | 3 | cost_aware_gross | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 3 | cost_aware_gross | None | 5.0 | zero | 719 | 341/378 | -9.571348 | 2481.2407 | 7191.4008 | 7191.4014 | 24.3378 |
| 4 | 3 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 3 | learned_net | None | 1.0 | zero | 715 | 315/400 | -4.048013 | 3543.9806 | 7151.0940 | 1430.2188 | 6.4926 |
| 4 | 3 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 3 | learned_net | None | 5.0 | zero | 715 | 315/400 | -8.639406 | 3543.9806 | 7151.0933 | 7151.0942 | 6.4926 |
| 4 | 3 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 3 | funding_shuffle | None | 1.0 | zero | 727 | 327/400 | -4.494756 | 3135.7463 | 7271.1294 | 1454.2259 | 10.8573 |
| 4 | 3 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 4 | 3 | funding_shuffle | None | 5.0 | zero | 727 | 327/400 | -9.163218 | 3135.7463 | 7271.1288 | 7271.1296 | 10.8573 |
| 12 | 1 | cost_aware_gross | 40.0 | 1.0 | selected | 152 | 129/23 | -16.439099 | -4900.8560 | 1517.9354 | 303.5870 | 99.8478 |
| 12 | 1 | cost_aware_gross | 40.0 | 1.0 | zero | 345 | 256/89 | -25.612785 | -6322.5923 | 3446.4626 | 689.2924 | 170.9585 |
| 12 | 1 | cost_aware_gross | 40.0 | 5.0 | selected | 152 | 129/23 | -19.365241 | -4900.8560 | 1517.9363 | 1517.9351 | 99.8478 |
| 12 | 1 | cost_aware_gross | 40.0 | 5.0 | zero | 345 | 256/89 | -32.256571 | -6322.5923 | 3446.4638 | 3446.4622 | 170.9585 |
| 12 | 1 | learned_net | 40.0 | 1.0 | selected | 155 | 132/23 | -16.022970 | -4694.4782 | 1548.0385 | 309.6077 | 97.4083 |
| 12 | 1 | learned_net | 40.0 | 1.0 | zero | 348 | 260/88 | -25.066877 | -6057.9987 | 3476.6006 | 695.3201 | 172.8345 |
| 12 | 1 | learned_net | 40.0 | 5.0 | selected | 155 | 132/23 | -19.007143 | -4694.4782 | 1548.0395 | 1548.0383 | 97.4083 |
| 12 | 1 | learned_net | 40.0 | 5.0 | zero | 348 | 260/88 | -31.768760 | -6057.9987 | 3476.6018 | 3476.6003 | 172.8345 |
| 12 | 1 | funding_shuffle | 0.0 | 1.0 | selected | 350 | 250/100 | -22.544307 | -4998.6534 | 3496.5095 | 699.3018 | 161.4227 |
| 12 | 1 | funding_shuffle | 0.0 | 1.0 | zero | 350 | 250/100 | -22.544307 | -4998.6534 | 3496.5095 | 699.3018 | 161.4227 |
| 12 | 1 | funding_shuffle | 0.0 | 5.0 | selected | 350 | 250/100 | -29.284568 | -4998.6534 | 3496.5105 | 3496.5092 | 161.4227 |
| 12 | 1 | funding_shuffle | 0.0 | 5.0 | zero | 350 | 250/100 | -29.284568 | -4998.6534 | 3496.5105 | 3496.5092 | 161.4227 |
| 12 | 2 | cost_aware_gross | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 2 | cost_aware_gross | None | 1.0 | zero | 335 | 171/164 | 8.023748 | 7373.4518 | 3351.9546 | 670.3910 | 21.2508 |
| 12 | 2 | cost_aware_gross | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 2 | cost_aware_gross | None | 5.0 | zero | 335 | 171/164 | 1.562152 | 7373.4518 | 3351.9531 | 3351.9550 | 21.2508 |
| 12 | 2 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 2 | learned_net | None | 1.0 | zero | 332 | 165/167 | 6.972546 | 6888.7504 | 3321.7508 | 664.3502 | 9.0429 |
| 12 | 2 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 2 | learned_net | None | 5.0 | zero | 332 | 165/167 | 0.569173 | 6888.7504 | 3321.7494 | 3321.7511 | 9.0429 |
| 12 | 2 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 2 | funding_shuffle | None | 1.0 | zero | 336 | 163/173 | 5.689001 | 6399.0910 | 3361.6411 | 672.3283 | 4.1862 |
| 12 | 2 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 2 | funding_shuffle | None | 5.0 | zero | 336 | 163/173 | -0.791269 | 6399.0910 | 3361.6398 | 3361.6414 | 4.1862 |
| 12 | 3 | cost_aware_gross | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 3 | cost_aware_gross | None | 1.0 | zero | 340 | 200/140 | 2.753743 | 5318.5227 | 3401.5077 | 680.3016 | 93.9101 |
| 12 | 3 | cost_aware_gross | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 3 | cost_aware_gross | None | 5.0 | zero | 340 | 200/140 | -3.803378 | 5318.5227 | 3401.5066 | 3401.5080 | 93.9101 |
| 12 | 3 | learned_net | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 3 | learned_net | None | 1.0 | zero | 343 | 195/148 | 3.764317 | 5762.3604 | 3431.2290 | 686.2459 | 82.6938 |
| 12 | 3 | learned_net | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 3 | learned_net | None | 5.0 | zero | 343 | 195/148 | -2.850098 | 5762.3604 | 3431.2278 | 3431.2293 | 82.6938 |
| 12 | 3 | funding_shuffle | None | 1.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 3 | funding_shuffle | None | 1.0 | zero | 340 | 195/145 | 3.844669 | 5765.0353 | 3401.2846 | 680.2570 | 87.9562 |
| 12 | 3 | funding_shuffle | None | 5.0 | selected | 0 | 0/0 | 0.000000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 12 | 3 | funding_shuffle | None | 5.0 | zero | 340 | 195/145 | -2.712023 | 5765.0353 | 3401.2835 | 3401.2849 | 87.9562 |

## Paired attribution

| Hours | Fold | Crossing | Gate minus legacy net/op | Funding minus cost-aware net/op | Funding minus shuffle net/op |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1.0 | 0.000000 | 0.000000 | 0.000000 |
| 1 | 1 | 5.0 | 0.000000 | 0.000000 | 0.000000 |
| 1 | 2 | 1.0 | -0.022954 | 0.000000 | 0.000000 |
| 1 | 2 | 5.0 | -0.018121 | 0.000000 | 0.000000 |
| 1 | 3 | 1.0 | 0.000000 | 0.000000 | 0.000000 |
| 1 | 3 | 5.0 | 0.000000 | 0.000000 | 0.000000 |
| 4 | 1 | 1.0 | -0.018435 | 0.464457 | -0.212766 |
| 4 | 1 | 5.0 | 0.321758 | 0.464570 | -0.263801 |
| 4 | 2 | 1.0 | -0.295988 | 0.534501 | 0.000000 |
| 4 | 2 | 5.0 | -0.669373 | 0.991571 | 0.000000 |
| 4 | 3 | 1.0 | 0.000000 | 0.000000 | 0.000000 |
| 4 | 3 | 5.0 | 0.000000 | 0.000000 | 0.000000 |
| 12 | 1 | 1.0 | 6.102370 | 0.416129 | 6.521337 |
| 12 | 1 | 5.0 | 11.170354 | 0.358099 | 10.277425 |
| 12 | 2 | 1.0 | 0.000000 | 0.000000 | 0.000000 |
| 12 | 2 | 5.0 | 0.000000 | 0.000000 | 0.000000 |
| 12 | 3 | 1.0 | 0.000000 | 0.000000 | 0.000000 |
| 12 | 3 | 5.0 | 0.000000 | 0.000000 | 0.000000 |

## Registered screens

```json
{
  "4": {
    "net_mse_bps2": {
      "cost_aware_gross": 3424.973843550628,
      "learned_net": 3425.621470864278,
      "funding_shuffle": 3424.7003541056883
    },
    "costs": {
      "1.0": {
        "selected_net_sum_bps": {
          "cost_aware_gross": 0.0,
          "learned_net": 0.0,
          "funding_shuffle": 0.0
        },
        "learned_zero_net_sum_bps": -20002.34508959052,
        "passes": false
      },
      "5.0": {
        "selected_net_sum_bps": {
          "cost_aware_gross": 0.0,
          "learned_net": 0.0,
          "funding_shuffle": 0.0
        },
        "learned_zero_net_sum_bps": -38796.03431608113,
        "passes": false
      }
    },
    "exploratory_lead": false,
    "profitability_confirmed": false
  },
  "16": {
    "net_mse_bps2": {
      "cost_aware_gross": 12745.843573134387,
      "learned_net": 12748.058738596863,
      "funding_shuffle": 12741.346146194808
    },
    "costs": {
      "1.0": {
        "selected_net_sum_bps": {
          "cost_aware_gross": -4500.325313990653,
          "learned_net": -3256.6222172419166,
          "funding_shuffle": -2991.7284083714744
        },
        "learned_zero_net_sum_bps": -10887.503254866118,
        "passes": false
      },
      "5.0": {
        "selected_net_sum_bps": {
          "cost_aware_gross": -9165.147316998542,
          "learned_net": -7352.25204602131,
          "funding_shuffle": -7023.819225745148
        },
        "learned_zero_net_sum_bps": -28809.41025631588,
        "passes": false
      }
    },
    "exploratory_lead": false,
    "profitability_confirmed": false
  },
  "48": {
    "net_mse_bps2": {
      "cost_aware_gross": 39739.65830508259,
      "learned_net": 39726.98829892295,
      "funding_shuffle": 39665.97084363223
    },
    "costs": {
      "1.0": {
        "selected_net_sum_bps": {
          "cost_aware_gross": -6822.226146018504,
          "learned_net": -6649.532631976287,
          "funding_shuffle": -9355.887402614415
        },
        "learned_zero_net_sum_bps": -5946.955601307718,
        "passes": false
      },
      "5.0": {
        "selected_net_sum_bps": {
          "cost_aware_gross": -8036.57521055932,
          "learned_net": -7887.964206380722,
          "funding_shuffle": -12153.09577348277
        },
        "learned_zero_net_sum_bps": -14130.618852317008,
        "passes": false
      }
    },
    "exploratory_lead": false,
    "profitability_confirmed": false
  }
}
```

Funding forecast MSE must be read separately: improved net MSE can reflect cancellation of gross errors.
One funding-label shuffle controls only the incremental funding component, not the entire gross signal.
Repeated TRAIN research, sparse settlements and overlapping labels prevent confirmatory claims.
An exploratory pass would require separately reserved confirmation; a failed screen closes this fixed-budget hypothesis.
Positive funding prediction corrections do not establish that profits arise from funding receipts.
