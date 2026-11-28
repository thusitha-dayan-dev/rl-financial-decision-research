# Independent postrun review

Review completed 2026-10-13. Decision: **STOP_COVERAGE_GAP**. The bounded run stopped correctly under the preregistered complete-coverage rule. This is a completed diagnosis and review of a stopped quality study; it is not a quality pass or an approval to resume.

## Independently verified evidence

The reviewer reconciled the saved status, request ledger, archive receipts, source pins, console trace and gap diagnostic. The eight readiness-bound files and four input hashes still match their original pins. Forty-one source/readiness/run/diagnostic files were hashed before and after review and remained unchanged; their hashes are recorded in postrun_review.json. The original readiness decision remains historically valid: the implemented stopping gate detected an actual source coverage failure.

All 24 saved requests are successful HTTP 200 GET records, ordered checksum first and ZIP second for January through December 2020. Every saved response body's length and SHA256 match its request receipt. All 12 ZIP digests match the corresponding filename-bound checksum text from the exact official allowlisted URL. Archive length, ETag and normalized Last-Modified agree with the frozen metadata. No remaining archive or alternate source appears in the request ledger.

The independent timestamp-only reader inspected all 12 saved ZIPs. It checked the one expected CSV member, size bounds, exact optional header/12-column structure, epoch milliseconds, open/close relationship, source month, ascending unique timestamps and each required TRAIN grid. It did not convert any numeric OHLC fields, including in-range fields. The first 11 archives exactly match their required TRAIN coverage and saved structural receipts, totaling 29,665 in-range rows. January's 2,494 before-TRAIN rows remain excluded.

December 2020 contains 2,971 of 2,976 required rows, with no unexpected timestamps. The five missing completed-close boundaries are:

- 2020-12-01 23:00 UTC
- 2020-12-01 23:15 UTC
- 2020-12-01 23:30 UTC
- 2020-12-01 23:45 UTC
- 2020-12-02 00:00 UTC

This independently reproduces the first mismatch at index 91: expected 1606863600000 ms, observed 1606868100000 ms. December's ZIP SHA256 is `920ba7cffac4b3b78bd85feed8c1ca8e8225dbfb088b4292d8465360507fdd52`. Its bytes match the saved official checksum response. That supports incompleteness in the downloaded source content rather than local download corruption; it does not establish why the archive producer omitted these bars.

## Limits and remaining scope

The run used 24 of 120 requests and 757,119 of 20,971,520 permitted body bytes. The request receipts span 12.893 seconds; saved run elapsed time is 12.914 seconds, below the 1,800-second limit. All checksum and ZIP bodies are below their individual caps. The 12 archives total 3,039,806 actual decompressed bytes, with each member below 2 MiB and the total below 80 MiB. These are receipt-based elapsed measurements; the documented inability to forcibly cancel every OS/DNS operation is unchanged.

Eleven archives passed coverage; the twelfth was integrity-verified but failed coverage. The remaining 35 archives were never requested. No train_premium.csv, features.csv, result.json or completion.json exists. This postrun review made no network request and did not run the success-only output verifier. No model or protected/price-outcome data was read, and no fitting, collector action or live order was performed by the review. Numeric OHLC validity was not independently reassessed in this timestamp-only closure.

The premium feature was not used by the original PPO model, so this gap does not establish a cause of its losses. Predictive utility and profitability remain untested. Previously failed gates are unchanged.

The reviewer also inspected the version README, verify_stopped.py and stopped_verification.json. Their reported counts and stopped-run interpretation agree with the independent reconciliation above. The saved-output verifier is a scoped check of these fixed artifacts, not a replacement for the stricter pre-access reader or a general validator for new inputs. This review checked its source and reconciled its saved output; it did not rerun the success-only verify_output.py.

## Next decision

Stop the exact complete-coverage quality protocol. Preserve the original run and all readiness/source artifacts. Do not interpolate, remove dates, retry the same run or automatically substitute another source. Investigating an official source for these same historical timestamps would require a separate prospective repair protocol with fixed sources, access limits, conflict rules and independent readiness review. Such an investigation would not automatically turn this failed coverage gate into a pass.
