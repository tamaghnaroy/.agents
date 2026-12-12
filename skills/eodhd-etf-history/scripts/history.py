"""Fetch a daily EODHD series and verify a separate backup."""

import argparse
import hashlib
import json
import math
import re
from datetime import date, datetime, timezone
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, build_opener
from uuid import uuid4


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(token, symbol, start, end):
    if not token or not re.fullmatch(r"[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+", symbol):
        raise ValueError("Supply a token and an exchange-qualified symbol.")
    start_date = date.fromisoformat(start)
    end_date = date.fromisoformat(end)
    if start_date.isoformat() != start or end_date.isoformat() != end:
        raise ValueError("Start and end must use YYYY-MM-DD.")
    if start_date > end_date:
        raise ValueError("Start must precede or equal end.")
    query = urlencode(dict(api_token=token, fmt="json", period="d", order="a",
                           **{"from": start, "to": end}))
    try:
        with build_opener(NoRedirect()).open(
            f"https://eodhd.com/api/eod/{symbol}?{query}", timeout=30
        ) as response:
            rows = json.load(response)
    except HTTPError as error:
        raise RuntimeError(f"EODHD returned HTTP {error.code}") from None
    except (URLError, TimeoutError):
        raise RuntimeError("EODHD connection failed") from None
    if not isinstance(rows, list) or not rows:
        raise ValueError("No daily bars returned.")
    dates = [date.fromisoformat(row["date"]).isoformat() for row in rows]
    if dates != sorted(set(dates)) or dates[0] < start or dates[-1] > end:
        raise ValueError("Invalid dates in provider response.")
    for row in rows:
        value = row.get("close")
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("Invalid closing price.")
    return dict(provider="EODHD", symbol=symbol, start=start, end=end,
                fetched_at=datetime.now(timezone.utc).isoformat(), rows=rows)


def save(history, output, backup):
    if output.resolve() == backup.resolve():
        raise ValueError("Choose distinct output and backup directories.")
    payload = json.dumps(history, allow_nan=False).encode()
    digest = hashlib.sha256(payload).digest()
    name = f"{history['symbol']}_{uuid4().hex}.json"
    for directory in (output, backup):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / name
        with path.open("xb") as stream:
            stream.write(payload)
        if hashlib.sha256(path.read_bytes()).digest() != digest:
            raise OSError(f"Verification failed for {path}")
    return output / name, backup / name


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for argument in ("symbol", "start", "end"):
        parser.add_argument(argument)
    parser.add_argument("output", type=Path)
    parser.add_argument("backup", type=Path)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if args.demo:
        token = "demo"
    else:
        token = os.environ.get("EODHD_API_TOKEN", "").strip()
        if not token:
            parser.error("Set EODHD_API_TOKEN in the process environment.")
    history = fetch(token, args.symbol, args.start, args.end)
    for path in save(history, args.output, args.backup):
        print(path)
