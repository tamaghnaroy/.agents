# Maintain, refresh and debug NSE index data

## Find the executed writer

Compare `deployment/cron/automated_tasks.cron`, installed crontab, supervisor results and the job log. Times are IST from the December 27, 2026 audit.

| Job and schedule | Script under `scripts/` | Writes and checks |
|---|---|---|
| `nse-data-refresh`, weekdays 10:30; `nse-constituents-refresh`, Saturday 08:00 | `refresh_nse_data.py`; Saturday uses `--only constituents` | Latest JSON files. Publisher validates index identity, date, duplicates, price and count logic. Per-file atomic replacement; the two files are separate writes. An invalid index retains prior files while valid siblings can publish. Logs `/var/log/ifim/nse_refresh.log`, `nse_constituents.log`. |
| `index-yield-refresh`, daily 02:30 | `refresh_index_yield.py --daily` | Registry master and PE/PB/DY. Registry upsert preserves selection flags. Yield conflict skips existing rows. Coverage state in `nse_index_yield_start`. |
| `index-tri-refresh`, daily 02:35 | `refresh_index_tri.py --daily` | TRI/NTR overlap can update rows. Coverage state in `nse_index_tri_start`. |
| `index-ohlc-refresh`, daily 02:40 | `refresh_index_ohlc.py --daily` | Daily levels, overlap updates and bounds/quality markers in `nse_index_ohlc_start`. |
| `index-sites-refresh`, day 1 monthly 02:50 | `refresh_index_sites.py --daily` | Site artifact links, dated weights, tracker names and `nse_index_sites_start`. Check per-index errors even after overall success. |
| `index-candles-1m`, daily 16:15 | `refresh_index_candles_1m.py` | Saved chart bars. Skips weekends and saved holidays. Supports `--only` for one index. Check recent stored bars before replaying. |
| Manual factsheets | `refresh_index_factsheets.py` | `--query` for stored results, `--only` for a single scrape/write. Follows discovered URLs. Check URL-keyed cache before expecting a fresh edition. No dedicated schedule found at audit. |
| Manual legacy ticks | `refresh_intraday_index.py` | Writes `nse_index_intraday`. Verify actual callers before touching job registration or schema. |

## Diagnose before retrying

1. Identify the index, requested asset and expected session. Resolve exact aliases per provider and table. Check cron skip, supervisor terminal status, effective date and newest persisted row/file. Compare per-index counts to the known coverage, not just global maximum timestamps.
2. Separate upstream availability, catalog drift, parsing, validation, database conflict policy and stale fallback. An old breadth URL returned 404 yet the fallback wrote usable output. The Dec 25/26 constituent runs exited 1 after publishing 25 of 26 indices because duplicate TARC triggered Microcap rejection. This proves validation behavior, with expected December roster still unverified.
3. For suspected membership issues, inspect unique normalized symbols, conflicting quote fields, independent dated roster and same-session breadth. A nominal target can vary. Preserve prior validated files when evidence is insufficient. The ETF-1199 duplicate-tolerance experiment was unmerged at audit; trace the active validator before assuming it is deployed.
4. For missing factsheets or weights, compare the registry key against the stored case, then compare source URL and edition or as-of date. Confirm whether a stale cached PDF, unavailable JSONP, or parser failure explains the gap. Separate URL discovery from extraction.
5. For bar holes, compare chart symbol, observed timestamp/source epoch, supported interval and expected trading session. Check embargoes, alias failures and partial counts. The Dec 24 batch returned bars for 132 indices and exited 2; Dec 25/26 success statuses were skips. Do not treat fetched/upsert-attempt counts as new distinct rows.

## Update or backfill

Use the existing writer and confirm supported flags with source or `--help`. Keep the requested index/interval narrow where supported. If a writer lacks that scope, stage a targeted replay outside production before using a broad job. Check prior state and how retries interact with conflict policies. For an authorized write, verify resulting series dates, counts and old/new boundaries; report skipped symbols and reasons. Stop bounded retries when the same invalid evidence repeats or required coverage cannot be verified.

Use repo DB connection handling with `SET TRANSACTION READ ONLY` for diagnosis. Start with catalog inspection and bounded, indexed per-index date/limit queries. Avoid costly unbounded counts over candle hypertables. Do not print environment values, signed URLs or raw candle logs containing query credentials. Use sanitized status markers and aggregate counts. Use the repo restart entry point only for a requested or necessary service restart.
