# EODHD API client guide

Use this upstream guide to select endpoints and parameters. For live requests use the fixed-host recipe in [history-api.md](references/history-api.md) with the process environment credential.

## Supported endpoints (Python client)

| Endpoint | Description | Key Parameters |
|----------|-------------|----------------|
| `eod` | Historical OHLCV | `--symbol`, `--from-date`, `--to-date` |
| `intraday` | Intraday bars | `--symbol`, `--interval` (1m/5m/1h) |
| `real-time` | Live quotes | `--symbol` |
| `fundamentals` | Company data | `--symbol` |
| `news` | Financial news with sentiment | `--symbol`, `--limit`, `--from-date` |
| `sentiment` | Daily sentiment scores | `--symbol`, `--from-date`, `--to-date` |
| `news-word-weights` | Trending topics in news (AI-processed, higher latency) | `--symbol`, `--from-date`, `--to-date`, `--limit` |
| `technical` | Technical indicators | `--symbol`, `--function`, `--period` |
| `dividends` | Dividend history | `--symbol` |
| `splits` | Stock splits | `--symbol` |
| `macro-indicator` | Macro data | `--symbol` (country code), `--indicator` |
| `screener` | Stock screener | `--filters` (JSON), `--sort`, `--signals`, `--limit`, `--offset` |
| `calendar/earnings` | Earnings calendar | `--from-date`, `--to-date` or `--symbol`¹ |
| `calendar/trends` | Earnings trends | `--symbol`¹ (comma-separated, required) |
| `calendar/ipos` | IPO calendar | `--from-date`, `--to-date` |
| `calendar/splits` | Stock splits calendar | `--from-date`, `--to-date` or `--symbol`¹ |
| `calendar/dividends` | Dividends calendar | `--symbol`², `--from-date`, `--to-date`, `--limit`, `--offset` |
| `economic-events` | Economic events | `--from-date`, `--to-date`, `--country`, `--comparison`, `--limit`, `--offset` |
| `insider-transactions` | Insider trading activity | `--symbol`, `--from-date`, `--to-date`, `--limit` |
| `exchange-symbol-list` | Exchange tickers | `--symbol` (exchange code) |
| `exchanges-list` | All exchanges | (no symbol needed) |
| `exchanges-details` | Exchange details + trading hours + holidays | `--symbol` (exchange code) |
| `eod-bulk-last-day` | Bulk EOD data | `--symbol` (exchange code) |
| `bulk-fundamentals` | Bulk fundamentals for exchange | `--symbol` (exchange code), `--symbols`, `--limit`, `--offset`, `--version` |
| `index-components` | Index constituents + historical membership | `--symbol` (index ID, e.g. `GSPC.INDX`) |
| `user` | Account details and API usage | (no parameters needed) |
| `us-quote-delayed` | US extended quotes (Live v2) | `--symbol` (comma-separated for batch), `--limit`, `--offset` |
| `ust/bill-rates` | US Treasury Bill Rates | `--filter-year`, `--limit`, `--offset` |
| `ust/long-term-rates` | US Treasury Long-Term Rates | `--filter-year`, `--limit`, `--offset` |
| `ust/yield-rates` | US Treasury Par Yield Curve Rates | `--filter-year`, `--limit`, `--offset` |
| `ust/real-yield-rates` | US Treasury Par Real Yield Curve Rates | `--filter-year`, `--limit`, `--offset` |
| `real-estate/countries` | Real Estate — covered countries + datasets (BIS) | `--sort`, `--limit`, `--offset` |
| `real-estate` | Real Estate — Selected Property Prices (SPP) for a country | `--symbol` (country code)³, `--re-type`, `--re-metric`, `--re-from`, `--re-to`, `--sort`, `--limit`, `--offset` |
| `real-estate/detailed` | Real Estate — Detailed Property Prices (DPP) | `--symbol` (country code)³, `--re-area`, `--re-property-type`, `--re-vintage`, `--re-freq`, `--re-from`, `--re-to`, `--sort`, `--limit`, `--offset` |
| `real-estate/detailed/series` | Real Estate — catalogue of available DPP series | `--symbol` (country code)³ |

> **¹ Calendar parameter mapping**: The Python client accepts `--symbol`, but the underlying API parameter is `symbols=` (plural). If you build curl commands directly, use `symbols=AAPL.US,MSFT.US` — using `symbol=` (singular) will be silently ignored, returning empty results with HTTP 200. For `calendar/earnings`, providing `symbols=` causes the API to ignore `from`/`to` dates.
>
> **² Dividends calendar parameter mapping**: The API uses bracket-style parameters: `filter[symbol]`, `filter[date_from]`, `filter[date_to]`, `page[limit]`, `page[offset]`. The Python client translates `--symbol`/`--from-date`/`--to-date`/`--limit`/`--offset` automatically. For raw curl, use the bracket format directly (see `references/endpoints/upcoming-dividends.md`).
>
> **³ Real Estate parameter mapping**: For the Real Estate endpoints, `--symbol` carries the ISO 3166-1 alpha-2 country `{code}` (case-insensitive, e.g. `US`). The API uses bracket-style filters (`filter[type]`, `filter[metric]`, `filter[area]`, `filter[property_type]`, `filter[vintage]`, `filter[freq]`, `filter[from]`, `filter[to]`) plus `sort`, `page[limit]`, `page[offset]`; the Python client translates `--re-*`/`--sort`/`--limit`/`--offset` automatically. `--re-from`/`--re-to` take period values (`YYYY-Qn` for SPP). See `references/endpoints/real-estate-selected-property-prices.md`.
>
> The table above covers Python client support only. An additional 30+ endpoints (Marketplace: options, ESG/Investverte, PRAAMS, TradingHours, tick data, logos, search, WebSockets, etc.) are documented in `references/endpoints/` and require curl or manual HTTP calls. See `references/endpoints/README.md` for the full index.

**API call costs**: Most endpoints cost 1 call. `technical` and `intraday` cost 5 calls. `fundamentals` costs 10 calls. News-related endpoints (`news`, `sentiment`, `news-word-weights`) cost 5 calls + 5 per ticker. Bulk endpoints cost 100 calls (+ N symbols if `--symbols` used). Marketplace endpoints (options, ESG, PRAAMS, index-components, tick data) typically cost 10 calls per request. See `references/general/rate-limits.md` for full details.

## Output requirements

- **State exact parameters**: symbols, date ranges, endpoints used
- **Separate facts from interpretation**: clearly distinguish API data from analysis
- **Note limitations**: mention missing fields, null values, date gaps
- **Use appropriate formats**:
  - Tables for multi-symbol comparisons
  - Bullet points for conclusions and insights
  - JSON/code blocks for raw data samples
- **Include reproducible commands**: token-redacted curl or client commands

## Guardrails

- **Never fabricate data**: if retrieval fails, report the error and command attempted
- **Validate before acting**: confirm symbol exists before making multiple calls
- **Respect rate limits**: avoid unnecessary duplicate requests
- **Handle errors gracefully**: provide actionable error messages
- **Warn on large requests**: ask for confirmation before broad multi-exchange pulls
- **Protect the API key**: never echo or print the token in plain text to the user. Always redact it in example commands (`EODHD_API_TOKEN=***`). If the user suspects exposure, ask them to rotate the key and configure the environment locally
- **Disclaim on advice**: when providing investment recommendations or analysis that could be interpreted as advice, include "This is not financial advice. Data is for informational purposes only."
- **Warn on stale data**: for real-time/intraday endpoints outside US market hours or on weekends/holidays, note that data may be delayed or from a prior session
- **Check Marketplace access**: before calling Marketplace endpoints (options, ESG, PRAAMS, TradingHours, tick data), warn that these require specific subscription tiers and consume 10+ API calls per request
- **Note currency context**: prices are in local exchange currency, not always USD — mention this when presenting data from non-US exchanges

## Common patterns

See `references/workflows.md` for detailed recipes.

### Core analysis workflows
1. **Single-ticker deep dive**: EOD + fundamentals + news + insider activity
2. **Peer comparison**: Screener + fundamentals for multiple symbols
3. **Event study**: Intraday bars around earnings/announcements
4. **Macro context**: Stock performance vs. economic indicators
5. **Technical analysis**: Price data + indicators (SMA, RSI, MACD)
6. **Options analysis**: Options chains + Greeks (from EODHD Marketplace)

### Building financial tools
7. **Stock screener / scanner**: Use `screener` endpoint with filters, then enrich top results with `fundamentals` and `eod` for display
8. **Portfolio dashboard**: Combine `real-time` (or `us-quote-delayed`) for live prices, `fundamentals` for holdings data, `eod` for historical P&L charts
9. **Dividend income tracker**: Use `calendar/dividends` + `fundamentals` (dividend yield, payout ratio) + `eod` for ex-date price context
10. **Earnings calendar app**: Use `calendar/earnings` + `calendar/trends` + `intraday` for pre/post-earnings price movement
11. **Backtesting engine data feed**: Bulk-fetch via `eod` or `eod-bulk-last-day`, use `technical` for indicator overlays, `splits` and `dividends` for adjustment
12. **Watchlist with alerts**: Use `real-time` or `us-quote-delayed` for price monitoring, `technical` for indicator-based triggers
13. **Market heatmap / sector view**: Use `screener` by sector, `eod-bulk-last-day` for daily moves, `index-components` for index breakdown

### Research and advice workflows
14. **Investment thesis research**: `fundamentals` (valuation, growth) + `news` (catalysts) + `insider-transactions` (conviction) + `sentiment` (market mood)
15. **Risk assessment**: `eod` (returns series) + `technical` (ATR, Bollinger) + PRAAMS risk-scoring endpoints (from EODHD Marketplace) + macro overlays
16. **ESG screening**: Investverte ESG endpoints (from EODHD Marketplace) + `fundamentals` for financial context
17. **Fixed-income analysis**: UST rate endpoints (bill, long-term, yield, real-yield) + `macro-indicator` for inflation/GDP context
18. **Currency analysis**: Forex pairs via `eod` (e.g., `EURUSD.FOREX`) + `macro-indicator` for interest-rate differentials
19. **IPO pipeline review**: `calendar/ipos` for upcoming offerings + `eod` + `fundamentals` for comparable public companies

## Example commands

```bash
# Historical prices
python scripts/eodhd_client.py --endpoint eod --symbol AAPL.US --from-date 2025-01-01 --to-date 2025-01-31

# Company fundamentals
python scripts/eodhd_client.py --endpoint fundamentals --symbol MSFT.US

# 50-day SMA
python scripts/eodhd_client.py --endpoint technical --symbol NVDA.US --function sma --period 50

# Company news with sentiment
python scripts/eodhd_client.py --endpoint news --symbol TSLA.US --limit 10

# Daily sentiment scores
python scripts/eodhd_client.py --endpoint sentiment --symbol AAPL.US --from-date 2025-01-01 --to-date 2025-01-31

# Trending topics in news (word weights)
python scripts/eodhd_client.py --endpoint news-word-weights --symbol AAPL.US --from-date 2025-01-01 --to-date 2025-01-15 --limit 20

# US inflation data
python scripts/eodhd_client.py --endpoint macro-indicator --symbol USA --indicator inflation_consumer_prices_annual

# Stock screener
python scripts/eodhd_client.py --endpoint screener --limit 20

# Insider transactions
python scripts/eodhd_client.py --endpoint insider-transactions --symbol AAPL.US --from-date 2025-01-01 --limit 50

# Upcoming IPOs
python scripts/eodhd_client.py --endpoint calendar/ipos --from-date 2025-01-01 --to-date 2025-03-31

# Stock splits calendar
python scripts/eodhd_client.py --endpoint calendar/splits --from-date 2025-01-01 --to-date 2025-01-31

# Bulk fundamentals for an exchange (first 100)
python scripts/eodhd_client.py --endpoint bulk-fundamentals --symbol NASDAQ --limit 100

# Bulk fundamentals for specific symbols
python scripts/eodhd_client.py --endpoint bulk-fundamentals --symbol NASDAQ --symbols AAPL.US,MSFT.US

# User account details and API usage
python scripts/eodhd_client.py --endpoint user

# US extended quote (Live v2)
python scripts/eodhd_client.py --endpoint us-quote-delayed --symbol AAPL.US,TSLA.US

# US Treasury Bill Rates for 2012
python scripts/eodhd_client.py --endpoint ust/bill-rates --filter-year 2012 --limit 100

# US Treasury Long-Term Rates for 2020
python scripts/eodhd_client.py --endpoint ust/long-term-rates --filter-year 2020

# US Treasury Yield Curve for 2023
python scripts/eodhd_client.py --endpoint ust/yield-rates --filter-year 2023

# US Treasury Real Yield Curve for 2024
python scripts/eodhd_client.py --endpoint ust/real-yield-rates --filter-year 2024
```

## References

### General Documentation
- **Getting Started**: `references/general/README.md` - Start here for setup and basics
- **Authentication**: `references/general/authentication.md` - API tokens, protocols (HTTPS/HTTP), CORS, security
- **Symbol Format**: `references/general/symbol-format.md` - How to format tickers correctly
- **Exchanges**: `references/general/exchanges.md` - Complete list of 70+ exchanges, coverage gaps
- **Update Times**: `references/general/update-times.md` - When data is refreshed
- **Rate Limits**: `references/general/rate-limits.md` - Quotas (~17 req/sec), optimization, error codes
- **Fundamentals API**: `references/general/fundamentals-api.md` - Complete guide to company fundamentals, ETFs, funds, and indices
- **Pricing & Plans**: `references/general/pricing-and-plans.md` - Subscription tiers, WebSocket limits, marketplace
- **Subscription Plans**: `references/subscriptions/README.md` - Detailed per-plan feature breakdowns
- **SDKs & Integrations**: `references/general/sdks-and-integrations.md` - Official Python/.NET/R SDKs, MCP Server, tools
- **Versioning**: `references/general/versioning.md` - API stability guarantees, backwards-compatibility
- **Glossary**: `references/general/glossary.md` - Financial, technical, and EODHD-specific terms

### Endpoint Documentation
- **Endpoint catalog**: `references/endpoints/README.md` - Overview of all endpoints
- **Individual endpoint docs**: `references/endpoints/*.md` - Detailed specs per endpoint
- **Analysis workflows**: `references/workflows.md` - Common usage patterns
- **Output template**: `templates/analysis_report.md` - Structured report format
