# EODHD request routing

Use HTTPS GET under `https://eodhd.com/api`. Supply `api_token` from `EODHD_API_TOKEN` and `fmt=json` unless the task needs CSV. Encode path segments and query values. Validate dates as YYYY-MM-DD before sending. Standard daily EOD costs one unit per ticker request. Bulk and intraday require plan access. Estimate billed units separately from HTTP request count and check plan limits.

| Task | Path and parameters |
|---|---|
| Resolve ticker, name or ISIN | `/search/{query}` with `type=stock\|etf`, `exchange=EXCHANGE` when known, and a useful `limit` (1–500). Match `Code`, `Exchange`, `Name`, `Type`, `Currency`, and ISIN when present. Search is active-only. |
| Find a venue or confirm listings | `/exchanges-list`; `/exchange-symbol-list/{EXCHANGE}` with bare comma-separated `symbols` for known codes and optional `type=etf\|common_stock`. Request `delisted=1` separately for inactive names. Compare all requested symbols to returned rows. Use the requested group code `US` as the EOD suffix even when the list reports a specific US venue. |
| Rename and calendar | `/symbol-change-history?from=YYYY-MM-DD&to=YYYY-MM-DD&fmt=json` covers US renames from 2021-04-05 and costs five units. Set both bounds explicitly. For other markets verify with venue or issuer records. Match `exchange`, `old_symbol`, `new_symbol` and `effective`. EOD history typically moves to the new symbol. Test for overlap before stitching and verify stable identity. For historical holidays use `/exchange-details/{EXCHANGE}?from=YYYY-MM-DD&to=YYYY-MM-DD` where entitled, or a verified archived exchange calendar. The v2 holiday response covers the current year. |
| Daily history | `/eod/{SYMBOL}?from=YYYY-MM-DD&to=YYYY-MM-DD&period=d&order=a&fmt=json`. Bounds are inclusive. Use daily bars before custom weekly/monthly aggregation. `period=w\|m` is available for provider periods. Omit the bounds deliberately for all available history. For scalar response shape and bounded lookups, use the filter rules below. |
| Split-only OHLC | `/technical/{SYMBOL}?function=splitadjusted&agg_period=d&from=YYYY-MM-DD&to=YYYY-MM-DD&order=a&fmt=json`. Join to daily history by session when also requesting adjusted close or volume. |
| Historical actions | `/splits/{SYMBOL}` and `/div/{SYMBOL}`, each with `from`, `to`, `fmt=json`. Response `date` is the effective split date or dividend ex-date. Parse the `split` field as new shares / old shares, including fractions and reverse splits. Dividend `unadjustedValue` is as paid and `value` is restated for splits. Check `currency`. Use `paymentDate` for a cash-payment schedule. |
| Bulk snapshot | `/eod-bulk-last-day/{EXCHANGE}?date=YYYY-MM-DD&type=eod&fmt=json`. For actions use `type=splits\|dividends`. Each request covers one date. For prices, optional comma-separated `symbols=AAPL.US,BMW.XETRA` may span exchanges and override path filtering. Action requests ignore `symbols` and may still charge for it. Omit it and filter locally. Identify price rows by `code` + `exchange_short_name` and action rows by `code` + `exchange`. Validate returned date and requested membership. For a panel calculate cost across exchange-session pairs, skip closed days, and checkpoint each accepted snapshot. |
| Intraday if explicitly requested | `/intraday/{SYMBOL}` with documented `interval=1m\|5m\|1h` and `from`/`to` as Unix seconds UTC. Five billed units per request. Max windows are 120, 600, and 7200 days respectively. US 1m may reach 2004; 5m and 1h start October 2020 subject to coverage. Raw OHLCV, no adjusted close. Resolve sessions in the exchange timezone with DST. Client-filter regular interval bar starts to `[open, close)` and account for early closes. Handle a separate closing-auction bar only if explicitly identified or verified. Deduplicate by listing/interval/timestamp and check expected bars. For earlier hourly history, label any hourly series constructed from 1m and use consistent session-anchored bins. [Intraday API](https://eodhd.com/financial-apis/intraday-historical-data-api) |
| Check entitlement or usage | `/internal-user`. Report only relevant quota and entitlement fields. Compare `apiRequestsDate` with current UTC day before treating `apiRequests` as today's usage. |

Common suffixes include US, LSE, XETRA, F, PA, TO and AU. XETRA and F are distinct. Currency comes from the specific listing. For markets missing from the current exchange list, check targeted coverage before attempting history. Do not switch to an ADR or another listing without labeling that change. Convert documented GBX quotes to GBP by dividing by 100 before comparing prices or combining them with GBP distributions. ETF share classes and routing may differ even for the same fund family or ISIN. [Exchange lookup table](general/exchanges.md)

Daily EOD and bulk JSON price bars are arrays. Read `date`, `open`, `high`, `low`, `close`, `adjusted_close`, and `volume`. Bulk adds listing identifiers. For bulk prices in CSV, use `Code`, `Ex`, and `Date` as the key. JSON `filter=extended` adds `name` and `type` for classification. Its technical metrics can be zero for dates older than 30 days. Extended `MarketCapitalization` and `Beta` are current figures even when the price bar is historical. Use the historical market-cap endpoint for supported historical observations. Intraday JSON uses Unix `timestamp` and includes OHLCV. Join that series by timestamp and listing. Check native descriptors before assuming a chosen plan supports the market, historical depth, cadence, and product. A coverage claim is not proof that a symbol has rows.

- For an API-returned daily scalar, EOD accepts `filter=last_date|last_open|last_high|last_low|last_close|last_volume`. With `fmt=json`, `last_close` returned a JSON number and `last_date` a JSON string in the VTI.US test. Bounds restrict the lookup: the January 2–5, 2024 request returned January 5's close, while a holiday-only lookup returned an empty array. If the answer needs both price and date, or an adjusted close, fetch bounded bars and select the last eligible row.
- For a follow-on intraday request, convert each requested local boundary to an aware exchange-time datetime, then an integer Unix second. Put these two integers in the outgoing query as `from=<unix_open>&to=<unix_close>`; do not substitute ISO dates or milliseconds. Trim any inclusive boundary row using the session policy.
- Validate response structure, limits and coverage before interpreting an empty result. A truncated search cannot establish absence. Narrow by known type/venue, raise the limit within its supported range, or check listing coverage independently. Preserve unresolved results.

Use this Python pattern for live calls. It fixes the provider host, disables redirects, and keeps authenticated URLs out of errors.

```python
import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import HTTPRedirectHandler, build_opener

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def get(parts, **params):
    token = os.environ["EODHD_API_TOKEN"].strip()
    if not token:
        raise ValueError("Set EODHD_API_TOKEN")
    path = "/".join(quote(part, safe="") for part in parts)
    query = urlencode({**params, "fmt": "json", "api_token": token})
    try:
        with build_opener(NoRedirect()).open(
            f"https://eodhd.com/api/{path}?{query}", timeout=30
        ) as response:
            return json.load(response)
    except HTTPError as error:
        raise RuntimeError(f"EODHD HTTP {error.code}") from None
    except (URLError, TimeoutError):
        raise RuntimeError("EODHD connection failed") from None

bars = get(("eod", "VTI.US"), period="d", order="a",
           **{"from": "2024-01-02", "to": "2024-01-05"})
```

Treat 401 as authentication, 403 as possible entitlement, 402 as payment/quota, and 404 as unresolved identity or missing coverage. Inspect status and sanitized response context. On a transient 429, use `Retry-After` when available or bounded backoff with jitter. Stop when daily quota is exhausted. Retry transport/5xx only with a bound. Check bulk/action entitlements and remaining billed units before launching large batches. Cache successful pulls and key checkpoints by source, listing, dataset, parameters, and snapshot date. An HTTP 200 can still carry an error payload or missing rows.

[Daily prices](https://eodhd.com/financial-apis/api-for-historical-data-and-volumes) · [Search](https://eodhd.com/financial-apis/search-api-for-stocks-etfs-mutual-funds) · [Listings](https://eodhd.com/financial-apis/exchanges-api-list-of-tickers-and-trading-hours) · [Bulk](https://eodhd.com/financial-apis/bulk-api-eod-splits-dividends) · [Actions](https://eodhd.com/financial-apis/api-splits-dividends) · [Limits](https://eodhd.com/help/limits)
