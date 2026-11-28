# Isolated execution-clock adapter

Approved contract: ../version4.81_production_timing/next_contract.md. Implement
the bounded adapter and literal tests only. No fits, model loads, market data,
protected test access, live orders, collector restart or parent source edits.

Modes: decision_close reproduces CryptoTradingEnv exactly under matched explicit
options (new instrumentation excluded); next_open queues a decision accepted at
close t and fills at raw open t+1. Requested/accepted/rejected/executed states
and decision/fill indices are separate. Episode observations stay77fields with
the inherited account schema; no new feature or action mask is introduced.

Support one position, historical funding, no entry shaping and deterministic
full fills (partial_fill_prob=0). Reject unsupported settings in both modes.
Defaults use user maker2/taker5bps; full baseline replay uses those same rates.
Preserve production leverage3, fixedsize8%, SL1.5/TP3,48bar cooldown and trailing
freeze. Other explicit fixture overrides must be declared. No dependencies upgraded.

At decision: cache equity, cash, notional=equity*size*leverage, allocation, fee,
2%allocation buffer, observed close, ATR and risk distances. Require cash at least
allocation+entryfee+buffer. Failed decision never becomes eligible after an
intrabar exit. At fill: quantity=fixednotional/(actual adverse fill+1e-8), no
resizing on future close. Reserve is authorization within this atomic step;
one position/no external cash mutations means no intervening cash flow before
open. Recheck cash sufficiency; reject if violated. No persistent pending orders
cross reset, truncation or data gaps.

Entry spread=open*spread_pct+decisionATR*.05; slippage uses actual open, declared
bps and the inherited observed opening-gap factor based on prior known close/
decisionATR. ATR risk distance=max(decisionATR,decisionClose*.005). New position
entry_step is the reached fill row; retain decision_step separately. Thus age
counts completed bars after the execution row; the entry bar is age0 at its
close. Same48threshold but shifted origin is disclosed as part of fill timing.

Existing positions process gaps as before. A new entry cannot gap through a stop
that did not exist before its fill; skip gap-level checks for that new position
only, then process reached high/low and inherited proximity-to-open ambiguity.
Protective stop cost inputs remain prior-row ATR and stop price. Trailing updates
use the reached completed candle and apply only later. Funding after intrabar
exits, marked equity, terminal settlement and cutoff behavior remain inherited.
Maker TP, ambiguous OHLC and gap slippage are simulator assumptions, not validated
exchange execution. Same-close and next-open are idealized zero/subbar-latency
proxies; next open is not guaranteed executable after candle-close publication.

Tests: exact baseline traces for longs/shorts, gaps/stops/funding/cutoffs;
literal next-open long/short entry/stop/terminal ledger and log reward;
decision-prefix causality under changed reached close/ATR/high/low;
occupied rejection surviving intrabar exit, cooldown boundary, insufficient
reserve, reset, end/gap boundaries, stop/TP ambiguity and old/new gap handling.
Use generated temporary parquet inputs only. Pin source/runtime and save evidence.
No test pass means learning/profitability. Independent final source/evidence review
and full regression suite required before reporting the adapter complete.
