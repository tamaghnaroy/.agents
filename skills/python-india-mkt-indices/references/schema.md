# PostgreSQL schema and observed freshness

December 27, 2026 read-only catalog snapshot. Recheck `pg_catalog` and Timescale hypertable metadata before relying on these definitions. Catalog definitions below cover all 14 dedicated index relations and two calendar dependencies. Columns show exact PostgreSQL types, nullability and defaults. Primary keys are backed by their listed unique indexes. Unbounded counts timed out on four hypertables. Indexed latest-date probes establish freshness for those tables. Global maxima do not establish completeness for an individual index.

### public.nse_equity_calendar_validation

```sql
year integer NOT NULL
status text NOT NULL
cm_dates date[] NOT NULL
unmatched_dates date[] NOT NULL
checked_at timestamp with time zone NOT NULL DEFAULT now()
fo_mismatch_dates date[] NOT NULL DEFAULT '{}'::date[]
fo_status text NOT NULL DEFAULT 'unavailable'::text
reason text NOT NULL DEFAULT ''::text
CONSTRAINT nse_equity_calendar_validation_pkey PRIMARY KEY (year)
CONSTRAINT nse_equity_calendar_validation_status_check CHECK ((status = ANY (ARRAY['consistent'::text, 'conflict'::text, 'unavailable'::text])))
CREATE UNIQUE INDEX nse_equity_calendar_validation_pkey ON public.nse_equity_calendar_validation USING btree (year);
```

Observed rows 1. Max `cm_dates` = {2026-01-15,2026-01-26,2026-02-15,2026-03-03,2026-03-21,2026-03-26,2026-03-31,2026-04-03,2026-04-14,2026-05-01,2026-05-28,2026-06-26,2026-08-15,2026-09-14,2026-10-02,2026-10-20,2026-11-08,2026-11-10,2026-11-24,2026-12-25}. Max `unmatched_dates` = {}. Max `checked_at` = 2026-12-24 07:03:19.287663+05:30. Max `fo_mismatch_dates` = {}.

### public.nse_holidays

```sql
segment text NOT NULL
year integer NOT NULL
sr_no integer NOT NULL
trading_date date NOT NULL
week_day text NULL
description text NULL
morning_session text NULL
evening_session text NULL
last_updated timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_holidays_pkey PRIMARY KEY (segment, year, trading_date)
CREATE UNIQUE INDEX nse_holidays_pkey ON public.nse_holidays USING btree (segment, year, trading_date);
```

Observed rows 578. Max `trading_date` = 2026-12-25. Max `last_updated` = 2026-12-24 07:03:19.287663+05:30.

### public.nse_index_candles_1m

```sql
candle_timestamp timestamp with time zone NOT NULL
index_symbol text NOT NULL
source_time_ms bigint NOT NULL
open double precision NOT NULL
high double precision NOT NULL
low double precision NOT NULL
close double precision NOT NULL
volume double precision NOT NULL DEFAULT 0
CONSTRAINT nse_index_candles_1m_pkey PRIMARY KEY (candle_timestamp, index_symbol)
CREATE INDEX nse_index_candles_1m_candle_timestamp_idx ON public.nse_index_candles_1m USING btree (candle_timestamp DESC);
CREATE INDEX nse_index_candles_1m_symbol_time ON public.nse_index_candles_1m USING btree (index_symbol, candle_timestamp DESC);
CREATE UNIQUE INDEX nse_index_candles_1m_pkey ON public.nse_index_candles_1m USING btree (candle_timestamp, index_symbol);
```

Latest candle 2026-12-24 15:42 IST, 25 Timescale chunks.

### public.nse_index_factsheets

```sql
index_name text NOT NULL
factsheet_url text NULL
methodology_url text NULL
factsheet_date text NULL
summary text NULL
portfolio_characteristics jsonb NULL
statistics jsonb NULL
beta jsonb NULL
correlation jsonb NULL
index_methodology text NULL
bloomberg_ticker text NULL
thomson_reuters_ticker text NULL
methodology_section text NULL
last_updated timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_factsheets_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_factsheets_pkey ON public.nse_index_factsheets USING btree (index_name);
```

Observed rows 22. Max `last_updated` = 2026-08-12 11:20:34.332789+05:30.

### public.nse_index_intraday

```sql
tick_timestamp timestamp with time zone NOT NULL
index_symbol text NOT NULL
index_name text NULL
section text NOT NULL
ltp double precision NULL
close_price double precision NULL
scrape_date date NOT NULL
CONSTRAINT nse_index_intraday_pkey PRIMARY KEY (tick_timestamp, index_symbol)
CREATE INDEX nse_index_intraday_tick_timestamp_idx ON public.nse_index_intraday USING btree (tick_timestamp DESC);
CREATE UNIQUE INDEX nse_index_intraday_pkey ON public.nse_index_intraday USING btree (tick_timestamp, index_symbol);
```

Observed rows 3,288,000. Max `tick_timestamp` = 2026-08-13 15:39:59+05:30. Max `scrape_date` = 2026-08-13.
Latest tick 2026-08-13 15:39:59 IST, 1 Timescale chunk.

### public.nse_index_list

```sql
index_name text NOT NULL
category text NOT NULL
index_key text NULL
index_symbol text NULL
significance integer NOT NULL DEFAULT 0
has_yield_data boolean NULL
last_updated timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_list_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_list_pkey ON public.nse_index_list USING btree (index_name);
```

Observed rows 144. Max `last_updated` = 2026-12-27 02:30:07.454989+05:30.

### public.nse_index_ohlc

```sql
index_name text NOT NULL
trade_date date NOT NULL
open double precision NULL
high double precision NULL
low double precision NULL
close double precision NULL
CONSTRAINT nse_index_ohlc_pkey PRIMARY KEY (index_name, trade_date)
CREATE INDEX nse_index_ohlc_trade_date_idx ON public.nse_index_ohlc USING btree (trade_date DESC);
CREATE UNIQUE INDEX nse_index_ohlc_pkey ON public.nse_index_ohlc USING btree (index_name, trade_date);
```

Observed rows 691,904. Max `trade_date` = 2026-12-24.
Latest trade date 2026-12-24, 1,894 Timescale chunks.

### public.nse_index_ohlc_start

```sql
index_name text NOT NULL
oldest_available date NULL
newest_available date NULL
backfill_complete boolean NOT NULL DEFAULT false
ohl_available_from date NULL
ohlc_violations integer NOT NULL DEFAULT 0
last_checked timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_ohlc_start_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_ohlc_start_pkey ON public.nse_index_ohlc_start USING btree (index_name);
```

Observed rows 133. Max `oldest_available` = 2022-10-03. Max `newest_available` = 2026-12-24. Max `ohl_available_from` = 2026-05-11. Max `last_checked` = 2026-12-27 02:48:07.341008+05:30.

### public.nse_index_pe_yld

```sql
index_name text NOT NULL
trade_date date NOT NULL
pe double precision NULL
pb double precision NULL
dy_pct double precision NULL
CONSTRAINT nse_index_pe_yld_pkey PRIMARY KEY (index_name, trade_date)
CREATE INDEX nse_index_pe_yld_trade_date_idx ON public.nse_index_pe_yld USING btree (trade_date DESC);
CREATE UNIQUE INDEX nse_index_pe_yld_pkey ON public.nse_index_pe_yld USING btree (index_name, trade_date);
```

Observed rows 214,786. Max `trade_date` = 2026-12-24.
Latest trade date 2026-12-24, 1,135 Timescale chunks.

### public.nse_index_sites

```sql
index_name text NOT NULL
category text NULL
site_url text NULL
factsheet_url text NULL
methodology_url text NULL
constituent_csv_url text NULL
weights_jsonp_url_sector text NULL
weights_jsonp_url_basic text NULL
index_name_for_jsonp text NULL
last_updated timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_sites_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_sites_pkey ON public.nse_index_sites USING btree (index_name);
```

Observed rows 160. Max `last_updated` = 2026-12-01 03:17:43.596413+05:30.

### public.nse_index_sites_start

```sql
index_name text NOT NULL
sites_scraped boolean NOT NULL DEFAULT false
weights_scraped boolean NOT NULL DEFAULT false
last_sites_check timestamp with time zone NULL
last_weights_check timestamp with time zone NULL
last_checked timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_sites_start_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_sites_start_pkey ON public.nse_index_sites_start USING btree (index_name);
```

Observed rows 160. Max `last_sites_check` = 2026-12-01 03:17:43.623325+05:30. Max `last_weights_check` = 2026-12-01 03:17:13.802258+05:30. Max `last_checked` = 2026-12-01 03:17:43.623548+05:30.

### public.nse_index_trackers

```sql
index_name text NOT NULL
tracker_name text NOT NULL
tracker_type text NOT NULL
last_updated timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_trackers_pkey PRIMARY KEY (index_name, tracker_name, tracker_type)
CREATE UNIQUE INDEX nse_index_trackers_pkey ON public.nse_index_trackers USING btree (index_name, tracker_name, tracker_type);
```

Observed rows 362. Max `last_updated` = 2026-12-01 03:17:13.161656+05:30.

### public.nse_index_tri

```sql
index_name text NOT NULL
trade_date date NOT NULL
tri_value double precision NULL
ntr_value double precision NULL
CONSTRAINT nse_index_tri_pkey PRIMARY KEY (index_name, trade_date)
CREATE INDEX nse_index_tri_trade_date_idx ON public.nse_index_tri USING btree (trade_date DESC);
CREATE UNIQUE INDEX nse_index_tri_pkey ON public.nse_index_tri USING btree (index_name, trade_date);
```

Observed rows 642,983. Max `trade_date` = 2026-12-24.
1,670 Timescale chunks.

### public.nse_index_tri_start

```sql
index_name text NOT NULL
oldest_available date NULL
newest_available date NULL
backfill_complete boolean NOT NULL DEFAULT false
ntr_available_from date NULL
last_checked timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_tri_start_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_tri_start_pkey ON public.nse_index_tri_start USING btree (index_name);
```

Observed rows 133. Max `oldest_available` = 2022-10-03. Max `newest_available` = 2026-12-24. Max `ntr_available_from` = 2015-01-01. Max `last_checked` = 2026-12-27 02:40:25.855575+05:30.

### public.nse_index_weights

```sql
index_name text NOT NULL
stock text NOT NULL
weight double precision NULL
group_name text NULL
group_weight double precision NULL
as_of_date date NOT NULL
CONSTRAINT nse_index_weights_pkey PRIMARY KEY (index_name, stock, as_of_date)
CREATE UNIQUE INDEX nse_index_weights_pkey ON public.nse_index_weights USING btree (index_name, stock, as_of_date);
```

Observed rows 53,985. Max `as_of_date` = 2026-11-30.

### public.nse_index_yield_start

```sql
index_name text NOT NULL
oldest_available date NULL
newest_available date NULL
backfill_complete boolean NOT NULL DEFAULT false
last_checked timestamp with time zone NOT NULL DEFAULT now()
CONSTRAINT nse_index_yield_start_pkey PRIMARY KEY (index_name)
CREATE UNIQUE INDEX nse_index_yield_start_pkey ON public.nse_index_yield_start USING btree (index_name);
```

Observed rows 133. Max `oldest_available` = 2026-03-04. Max `newest_available` = 2026-12-24. Max `last_checked` = 2026-12-27 02:32:01.02958+05:30.

Database reconciliation: Microcap 250 is registered as `NIFTY MICROCAP 250`, historical provider group `BROAD MARKET INDICES`, registry quote symbol `NIFTY MICROCAP250`. No Microcap factsheet row was present in PostgreSQL. Weight history contains five dates for `Nifty Microcap 250`, through November 30, 2026. That does not establish a December roster.
