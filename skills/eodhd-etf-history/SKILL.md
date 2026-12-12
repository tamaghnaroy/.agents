---
name: eodhd-etf-history
description: Resolve EODHD equity and ETF listings and fetch, adjust, align, analyze, or archive historical prices, volume, splits, and dividends. Use for EODHD history, cross-market comparisons, bulk snapshots, and ETFPlatform cache investigation.
---

# EODHD equity and ETF history

## Credential

Read `EODHD_API_TOKEN` from the process environment for each live API workflow. On Windows, if absent, load the saved user variable into the current shell. If still absent, ask the user to configure it locally. Keep the value and authenticated URLs out of chat, command arguments, logs, and artifacts. [API execution](references/history-api.md)

```powershell
if (-not $env:EODHD_API_TOKEN) {
    $env:EODHD_API_TOKEN = [Environment]::GetEnvironmentVariable('EODHD_API_TOKEN', 'User')
}
```

## Plan the request before fetching

1. **Identify the listing.** Use the provider's exact `CODE.EXCHANGE`. For a clear US listing use `.US` (including NYSE, Nasdaq and NYSE Arca). For an unknown or ambiguous name, ticker, or ISIN, search once with the known venue/type. Match code, name, listing currency, asset type, and share class. Use venue-specific data for dual listings. Ask one focused question only if a material ambiguity remains. Search covers active instruments. Use the delisted list or rename history for historical names.
2. **Choose the endpoint.** Use daily `/eod/{symbol}` once per ticker for a time range or small basket. Use `/eod-bulk-last-day/{exchange}` for a broad snapshot on one session. Estimate both request count and billed units before choosing. A whole-exchange pull costs 100 units; filtered bulk costs 100 plus one per symbol. Check every bulk row's actual date. Holidays and future dates can silently return an earlier session. Use `/div` and `/splits` for events, and `/technical/{symbol}?function=splitadjusted` for split-only prices. [Exact paths and parameters](references/history-api.md)
3. **Choose the price and share bases.** EOD `open/high/low/close` are raw, `adjusted_close` includes splits and dividends, and `volume` is already split-adjusted. Use adjusted close for a dividend-adjusted return proxy. Derive fully adjusted OHLC using each day's `adjusted_close / close` before resampling. Pair split-only prices with provider volume for turnover. Do not apply dividend factors to volume or add distributions to an adjusted-close return.
4. **Set the calendar and baseline.** Use inclusive ISO dates and each listing's completed trading sessions. Extend the fetch backwards for the prior close, prior period-end or rolling lookback when needed. Sort, deduplicate by listing and session, check missing sessions with listing lifetime and market calendar, then trim to the requested output window. For comparisons on common dates, align price observations before calculating returns over matching start and end dates. Never turn an exchange holiday into a zero return by default. [Transformations and validation](references/history-transforms.md)
5. **Deliver an executable plan or verified result.** For each source give the path, literal parameters, and native response fields to read. State the coverage or entitlement limit that affects the request, and what can be returned when that limit binds. For joined data give the keys, timestamp policy, and treatment of missing rows. Report the data actually obtained and its basis. Keep inputs from the same retrieval for reproducibility.

## Run the workflow

Run the commands from this skill directory. Use the direct API recipe for search, advanced parameters, or scripted batches. One script can resolve known constraints, fetch the data, validate it, and compute the result without repeated agent turns. [Exact request recipe](references/history-api.md)

```powershell
python scripts/history.py VTI.US 2024-01-02 2024-01-05 ./prices ./backup
```

The backup helper writes two new JSON files and checks their hashes against the payload. For offline use, load either file with `json.loads(Path(file).read_bytes())` and analyze its `rows`. Compare the stored dates with the requested range and flag stale or missing data. Update by listing and session. Validate before replacing an archive and keep prior versions if adjusted history changes. Choose a separate device for protection against drive failure.

For the EODHD-backed dashboard cache, use the documented broker path and check the actual stored rows. [ETFPlatform cache](references/etfplatform-cache.md)

For history joined to FX, earnings, fundamentals, index membership, ETF holdings, news, or vendor indicators, use the short [historical joins reference](references/history-joins.md).

For other EODHD datasets, use the optional [upstream endpoint guide](eodhd-api-guide.md) and its linked support matrix. Apply the credential instructions above. The upstream resources are from [EODHD v0.3.7](https://github.com/EodHistoricalData/eodhd-claude-skills/tree/9f58532c53665eefe366a0d2e7015c210464defb/skills/eodhd-api). [License](LICENSE-eodhd-api)
