---
name: python-india-mkt-indices
description: Use, maintain, refresh, or debug NSE index data in PyhtonForIndianStockMarkets, including index identity, membership, factsheets, weights, trackers, breadth, OHLC, TRI, valuations, and intraday feeds.
---

# NSE index workflows

Use the [System 1 ground-truth reference](https://app.notion.com/p/443c06f8b96581069e50dbb95fe7161a?pvs=204) for verified lineage, registry inventory, and audit context. Its December 27, 2026 findings describe that scan. Recheck active code, PostgreSQL and deployment for current state. The working repo is `~/code/PyhtonForIndianStockMarkets`. Use its `.venv/bin/python`, `src/NseIndia/nse_unified/` for shared NSE logic, `src/App/backend/app.py` for active routes, and `deployment/cron/` for schedules. Follow its AGENTS.md.

## Pick the source

| Need | First route | Critical distinction |
|---|---|---|
| Identify an index | `/api/indices/list`, `nse_index_list` | Keep DB name, provider key, MarketWatch symbol and chart symbol separate. |
| Membership, eligibility, methodology, weights, or factsheets | [Reference and membership](references/reference-data.md) | Require dated evidence for a historical roster. Membership, weights, and count answer different questions. |
| Prices, breadth, OHLC, TRI, PE/PB/yield, candles or ticks | [Market and derived data](references/market-data.md) | Carry the correct source, timestamp, interval and coverage. |
| Refresh, repair, monitor or diagnose | [Operations](references/operations.md) | Check the active writer, actual schedule, terminal status and persisted coverage before retrying. |
| Query or change schema | [PostgreSQL schema snapshot](references/schema.md) | Verify live DDL read-only before using an observed shape as a contract. |

## Operating contract

- Resolve the requested index and date before selecting a feed. Match the exact key in the destination table. Use normalized matching to discover candidates and check ambiguity before relying on an alias.
- For a read-only request, prefer stored queries and read-only transactions. Some GET endpoints refresh and upsert by default. The saved minute-candle API supports `refresh=false`.
- Distinguish publisher observation date, effective date, exchange timestamp, file mtime, and DB write time. Report freshest usable evidence and coverage. Return unknown when evidence does not establish the requested membership or session.
- Start with existing readers and writers. Verify current deployed code before changing anything. A successful wrapper run may have skipped a holiday, published partial coverage, or left earlier records untouched. Keep diagnosis read-only unless the task authorizes mutation.
- When verified routes or storage semantics change, revise the affected reference and reconcile the Notion lineage where authorized. Keep incident observations dated, and record unverified issues as open.
