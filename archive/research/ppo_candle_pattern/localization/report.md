# Does the synthetic layer gap also appear for BTC?

**Synthetic: both stages reduced single-chart linear readability. BTC: no consistent reproduction for the tested economic target.** Three frozen candle-only models gave the following correct counts on the same 192 synthetic charts. The LSTM output was reconstructed from the saved extractor vectors at zero initial state. Passing the reconstruction through the frozen actor MLP matched the original saved actor vectors to numerical tolerance.

|Seed|Extractor|Actor LSTM|Final actor MLP|
|---|---:|---:|---:|
|42|182|152|116|
|43|169|123|114|
|44|166|139|121|

For every seed the same linear decoder lost accuracy in both intervals. Only seed 42 cleared the previous readability threshold at the LSTM. All 96 twins per seed retained correct relative ordering at that stage. This comparison concerns a labeled linear probe and single-chart resets. Lower accuracy does not establish irreversible information loss.

## BTC evidence

Used all three previously completed hourly-history BTC checkpoints with their own frozen normalizers. Each probe fitted 733 flat starts on the earlier TRAIN partition. Each later chronological block contributed 205 starts (615 total, the same timestamps across seeds), with zero outcome ties on evaluation. At each start labels compared one simulated LONG and one SHORT entered at the following close and left to settle under native execution and base costs within 96 bars. WAIT paid zero. The three evaluation blocks had 126, 116 and 88 LONG-better starts, respectively. Availability and non-overlap were enforced before scoring. No future outcomes entered the policy or probe features; fitting the supervised readouts required labels from the fitting partition only.

|Seed|Block|Extractor balanced accuracy|LSTM|Actor|Extractor mean net, USDT/start|Actor mean net|Native mean net incl WAIT|
|---|---:|---:|---:|---:|---:|---:|---:|
|42|1|51.0%|51.2%|49.7%|-8.22|-7.86|-3.46|
|42|2|45.6%|47.9%|46.6%|-7.76|-7.62|-2.00|
|42|3|48.7%|53.4%|53.1%|-8.55|-6.38|-1.69|
|43|1|43.1%|50.4%|49.8%|-10.09|-7.66|-4.01|
|43|2|52.4%|48.3%|49.3%|-7.20|-8.15|-8.97|
|43|3|52.1%|51.2%|53.2%|-7.31|-7.16|-4.39|
|44|1|49.2%|51.7%|48.0%|-6.22|-6.19|-2.40|
|44|2|52.5%|51.9%|48.0%|-6.04|-7.44|-5.68|
|44|3|51.2%|49.1%|53.1%|-6.35|-4.74|-3.60|

No seed had an extractor above both chance and its actor in every block. Pooled paired 95% intervals for extractor minus actor balanced accuracy were −4.33 to +1.36, −4.98 to +1.18, and −3.48 to +3.79 percentage points for seeds 42/43/44, respectively. All forced-side probe means were negative in all blocks. Always LONG averaged −2.27, −6.70 and −6.50 USDT per start by block; always SHORT averaged −9.95, −8.32 and −8.04. The native policy could abstain, with negative means in every block. These figures are simulated per-start, base-cost, historical development measurements, not a model-selection or profitability test.

The BTC probe uses the completed daily+hourly market models, a once-per-96-bars flat reset, a single delayed entry and a bounded exit. The original hourly evaluation used full 1,024-bar mandates with recurrent and account state carried between decisions. These measurements neither reproduce that PnL nor estimate the causal contribution to its losses. The fixture and BTC targets, checkpoints and market histories differ. An unmeasured BTC pattern or another horizon can still behave differently. Close this diagnostic without applying a market architecture change. The independent BTC hourly versus quarter-hour comparison retains its registered decision.

Internal checks covered frozen model/scaler hashes, native probability reconstruction, ledger/equity reconciliation and saved action/label/metric arithmetic. The first BTC check stopped before writing labels: its 0.000001 USDT cash tolerance was tighter than simulator rounding (observed difference 0.000439 USDT). A 0.005 USDT bound was used alongside exact entry step, direction and closure checks on the completed run. No PPO fitting or reserved data access.

[Fixed design](../localization_plan.md) · [Synthetic data](synthetic.json) · [BTC results, all blocks](btc/result.json) · [BTC implementation](../btc_localize.py) · [Previous document bytes](baseline/mapping.json).
