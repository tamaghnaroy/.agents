# Numeric, intraday and derived data

| Need | Reader or route | Storage and upstream |
|---|---|---|
| Current heatmap, quote or breadth | `GET /api/indices/all_quotes`, `indices.get_heatmap_quotes`, `/ws/indices` | Live NSE `/api/allIndices`, bounded process fallback and latest `data/nse_indices.json`. WebSocket bridge streams in process. `data/advances_declines.json` is a separate latest snapshot. |
| Member quote | `/api/indices/constituent_stock_quote` or `/api/indices/constituent_stock_quote_compact` | MarketWatch, short per-index caches and dated local quote files. Check `quoteSource`, `quoteAsOf`, `quoteCoverage`, `quoteObserved` and `quoteExpected`. Partial quotes do not establish membership or full weights. |
| Daily price OHLC | `GET /api/indices/ohlc` at daily resolution | `nse_index_ohlc`, `index_ohlc.py`, Nifty Indices `POST /BackPage/getHistoricaldatatabletoString`. Older rows can lack open/high/low. |
| Gross and net total return | `/api/indices/tr`, `/api/indices/ntr`, `/api/indices/has_ntr` | `nse_index_tri`, `index_tri.py`, `POST /BackPage/getTotalReturnIndexString`. TRI and NTR are levels, distinct from price close and percentage return. |
| Valuation | `/api/indices/pe`, `/api/indices/pb`, `/api/indices/div_yield` | `nse_index_pe_yld`, `index_yield.py`, `POST /BackPage/getpepbHistoricaldataDBtoString`. NULL stays missing. |
| Saved one-minute bars | `GET /api/intraday/index/1min?refresh=false` for stored-only | `nse_index_candles_1m`, `intraday_index.py`. Default refresh may write. Chart storage uses provider symbol. |
| Live intraday charts | `/api/indices/ohlc` with supported intraday interval and both bounds | `historical.get_index_chart_history` resolves via `charting.nseindia.in/v1/exchanges/symbolsDynamic`, segment IDX, then `/v1/charts/symbolHistoricalData`. This is separate from saved bars. |
| Live LTP ticks | `GET /api/intraday/index` | NSE `/api/chart-databyindex-dynamic`. The separate manual tick writer persists `nse_index_intraday`; the live route reads the feed directly. |

For heatmap inspect `X-Quote-Source`, `X-Quote-As-Of` and `X-Quote-Coverage`. Check trade date and per-index row coverage for daily levels. Compare `candle_timestamp` with `source_time_ms` and expected sessions for intraday. An after-close timestamp or maximum over the whole table cannot establish regular-session coverage. Apply the equity holiday and special-session checks relevant to the active job.

Provider-calculated numeric results include TRI, yield and published constituent weights. Locally derived results include VWAP, FFMC-based cap weight and chart aggregation. Keep official exchange weights distinct from computed weights; partial constituent quotes do not support full-universe cap weights. Narrative methodology and fund associations provide context and never establish executable quotes.

[Publisher historical reports](https://www.niftyindices.com/reports/historical-data) · [Observation contract handoff](https://github.com/tamaghnaroy/PyhtonForIndianStockMarkets/blob/master/docs/handoff/observation-contract.md)

## Inspect stored candles without refreshing

Use `GET /api/intraday/index/1min` with `index=<stored chart symbol>`, `refresh=false`, and optional ISO 8601 `from_time` and `to_time` with explicit offsets. Expect `refresh_status=skipped` and inspect `count` and timestamps. If empty for a familiar index, check the exact chart storage symbol and bounds before concluding that no data exists. The DB equivalent is a read-only, timestamp-bounded query on `nse_index_candles_1m` filtered by `index_symbol`.
