# v4.36 L2 feature timing and quote-quality correction

The live collector can continue while this offline input audit runs. This
change fixes the new feature-data probe, not the original PPO policy or its
historical negative trading results. No model was trained or evaluated here.

## Confirmed defects

The v4.35 probe read raw depth responses directly. It interpreted laptop
receipt time as exchange UTC, ignored the collector's quote rejection decision,
and measured freshness only from receipt, rather than also from exchange event
time. Hash-valid payloads alone do not establish a usable, causally available
observation. Clock differences and late responses can affect candle joins.

Six regression cases reproduced the old behavior before the fix: local-clock
lookahead, using rejected quotes, treating late-received old events as fresh,
failure on an uncommitted HTTP error response, accepting a mismatch between a
committed quote and raw book, and ignoring a corrupted committed-tick hash.

## Correction

The reader now matches hash-verified committed `paper_tick` quotes to their
hash-verified raw depth responses. It uses the collector's monotonic-clock-based
server receipt estimate plus the recorded clock uncertainty, rounded upward,
as the earliest safe decision boundary. Candle retrieval ends at the lower
receipt bound so an uncertain end time cannot introduce an unclosed candle.

Collector-rejected quotes are explicit exclusion markers and cannot produce
features or silently restore an older quote. Their timing uses the committed
server timestamp plus the collector's maximum allowed 1000ms clock uncertainty,
because rejected ticks do not retain quote-specific uncertainty. Freshness
checks both receipt age and exchange event age. Uncommitted responses do not
become observations. Invalid accepted-quote timing or raw/quote disagreement
fails visibly. The decoder trusts the pinned collector's recorded server clock
estimate; this is not independent clock synchronization or achieved-fill proof.

## Fixed-input before/after evidence

`capture_snapshot.sqlite` is a consistent SQLite backup read from the live DB.
The collector was not stopped, rewritten or restarted. Both exports use this
same frozen capture and identical candle inputs; the candle SHA-256 is
`9cb668ab3ac02b3dec85f9bbce621b965daff1570608929776697016fd296c59`.

- 2,734 captured ticks: 2,731 eligible books and 3 collector-rejected quotes.
- 62 completed 15-minute candles; all still have an eligible prior fresh book.
- Six of 62 feature rows select a different book after the correction.
- For those six old selections, the receipt uncertainty interval crosses the
  decision boundary by 17–463ms. None has an exchange event definitively after
  the candle boundary, and none has a receipt lower bound after it. This is
  demonstrated boundary ambiguity, not proof of six actual future observations.
- None of the three rejected quotes was selected at these 62 candle closes;
  their inclusion was a confirmed latent defect, not an observed corrupted
  feature row in this frozen sample.
- Forward price labels mature at counts 61/58/46/0 for 1/4/16/96 bars.
  These are price returns, not net trading PnL.

`comparison.json` identifies the changed rows; `timing_evidence.json` records
their original event times and server receipt bounds. Before-source copies and
before/after exports are preserved. Existing v4.35 exports remain historical
evidence but should be regenerated with this corrected reader before modelling.

## Verification and remaining project work

`python -m unittest discover -s tests -q`: 213 tests passed, including six new
regressions. The 14 focused order-book tests also pass. Collector source pins
are checked separately in `verification.json`; no pinned collector files changed.

Further model research does not depend entirely on the live collector. The
completed v4.33 synthetic positive control still shows an unresolved learning
gap between the custom and flat extractors. The v4.34 gradient study is only
descriptive and does not establish that clipping caused that gap or real market
losses. A separately specified, paired synthetic architecture diagnostic is a
next independent research task; it has not been launched by this correction.
Do not infer a profitable strategy from this input fix or start a blind 2M run.

To export a later capture, use a new output filename:

```powershell
python experiments/orderbook_feature_probe.py --out versions/version4.36_l2_time_quality/later_capture.parquet
```
