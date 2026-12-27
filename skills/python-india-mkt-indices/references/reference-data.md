# Identity, constituents and reference data

## Resolve the universe

`GET /api/indices/list` reads `nse_index_list`. Read canonical `index_name`, `category`, `index_key`, `index_symbol`, `significance` and yield coverage. `index_key` identifies a historical provider grouping. `significance` is a curated ingestion filter. Compare this registry with the live `/api/allIndices` catalogue and the separate 26-index `NIFTY_INDICES` list in `scripts/refresh_nse_data.py`. They serve different coverage boundaries.

## Membership decision

- For a current candidate roster, use `GET /api/indices/constituents_stocks` or `indices.get_stocks_in_index`. MarketWatch `/api/NextApi/apiClient/marketWatchApi` uses `functionName=getIndicesData` and the case-preserved catalogue symbol. `priority=0` denotes members, `priority=1` the index summary. The list endpoint can fall back to local files and exposes neither full validation nor an exchange as-of field.
- For a defensible historical roster, use an official constituent roster or publisher changes effective for the requested session. Inspect `nse_index_weights` at an exact `as_of_date` for dated corroboration and assess its coverage. Factsheet counts cannot identify missing symbols. Compare symbol sets when a roster is available.
- Publisher methodology and reconstitution announcements govern membership eligibility. Corporate actions can change live counts. Microcap 250 weight snapshots on July–November 2026 month ends held 252, 252, 254, 253 and 251 distinct keys. The September and November factsheets corroborate 254 and 251 respectively. These dated observations do not establish the December 24 roster.
- Collection eligibility is separate. `/api/intraday/equity/targets?index=NIFTY50` intersects the active equity target registry with validated 50-member NIFTY 50 membership. Check this route's specific count and fallback policy before extending it to other indices.
- `data/index_constituent/` holds latest valid symbol lists. `data/index_constituent_quotes/` holds dated latest valid quotes. Alias and legacy files can coexist. This job has no per-session archive. Inspect quote exchange timestamps before treating a member list as current.

## Static, periodic and alternative sources

| Asset | Lineage | Caveat |
|---|---|---|
| Methodology and identity | Publisher HTML/PDF/CSV via `index_sites.py`, `nse_index_sites` | Official rules and effective notices take precedence for eligibility. Launch/base fields change infrequently. |
| Parsed factsheets | `scripts/refresh_index_factsheets.py`, `index_factsheet.py`, `nse_index_factsheets`, `GET /api/indices/factsheet` | One row per index. Use `factsheet_date` for edition and `last_updated` for ingestion. No Microcap row at audit. |
| Raw PDFs | `src/NseIndia/nse_unified/.debugtemp/pdf_cache` | URL-keyed cache has no age/edition check. A stable URL may serve a new edition. Archived bytes and parsed rows need separate verification. |
| Official weights and sectors | Nifty Indices JSONP through `index_sites.py`, `nse_index_weights`, `GET /api/indices/index_weights` | Periodic and potentially partial. API defaults to latest; use `as_of_date` when requested. Verify `stock` keys map to trading symbols. |
| Fund tracker associations | Publisher index sites, `nse_index_trackers`, `GET /api/indices/trackers` | Reference links can lag the provider and have incomplete coverage. |
| Industry and ISIN | On-demand constituent CSV, `indices.get_index_constituents_csv` | Current provider labels and IDs. Verify dates before historical use. |

Factsheet extraction can populate methodology, constituent count, launch and base dates, base value, calculation frequency, rebalancing, sector weights and top constituents within `portfolio_characteristics`. Keep missing fields unknown. Cross-check the PDF edition when parsing fails or values conflict.

Exact-case SQL lookup is a known drift point. Registry `NIFTY MICROCAP 250` can miss `Nifty Microcap 250` in weights even though both identify the same index. Check stored spelling in each relation. Current factsheet and model inputs can be absent independently of index existence.

Publisher references: [methodology](https://www.niftyindices.com/resources/index-methodology), [reconstitution calendar](https://www.niftyindices.com/resources/index-rebalancing-schedule), [Microcap index page](https://www.niftyindices.com/indices/equity/broad-based-indices/nifty-microcap-250), [historical data offerings](https://www.niftyindices.com/offerings/data-subscription).
