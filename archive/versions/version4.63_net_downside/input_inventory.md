# Existing-input inventory after the closed downside pilot

The frozen60feature schema already contains12 volume/flow indicators: volume
ratio, OFI_sma_10 and cvd_14 at15m/1h/4h/1d. It is incorrect to say the model has
no volume/order-flow information. The raw Futures schema additionally retains
trade count, quote volume and taker-buy quote volume, which are not direct
members of the current60. These fields are not newly discovered arithmetic
bugs, nor evidence that adding them guarantees a better model.

Read48 verified cached archives:47 monthly2020-01 through2023-11 plus one daily
2019-12-31 warmup. Restrict data to the TRAIN end2023-11-11 18:15 UTC after the
15-minute open-to-decision timestamp shift. November's remaining embargo rows
are parsed in their monthly ZIP, not used in statistics or future targets.
No later archive or validation/test data rows were read. A previous raw parquet
inspection read schema/footer metadata only, not its data pages.

All132,938 TRAIN rows have matching coverage. Raw close, base volume and base
taker-buy volume match saved values at float32 precision:398,814 comparisons.
Trade counts are integer and nonnegative; buy volumes do not exceed totals.
There are11 zero-activity rows. Counts have60,589 distinct values. The loader
for the next pilot must preserve explicit zero handling, completed-bar timing,
prior-only rolling histories and source checksums.

The v4.64 protocol tests a single four-feature activity/size/quote-flow bundle
against the matched frozen mean baseline and one shuffled control. This is a
new explanatory hypothesis, not a repair to the failed q10 rule. No extra live
collection is necessary for this bounded comparison. Basis/open-interest input
availability was not established by this inventory and is not claimed here.

Reproduce inventory (no labels or fits):
```powershell
python scratch/v463_input_inventory.py
```
