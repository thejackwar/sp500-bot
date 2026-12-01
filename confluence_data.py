"""
Download intraday bars (pre-market + regular session) for the confluence study.

For each symbol, saves 5-minute bars from 04:00 to 16:00 New York time, with
volume, bar VWAP and trade count, so the analysis can measure:
  - pre-market gap and pre-market volume
  - opening range at 5/10/15/20/30/45 minutes
  - VWAP (built from the bar VWAPs and volumes)
  - relative volume vs the previous 20 days
  - an approximate CVD (volume signed by each bar's direction)

Output: reports/analysis/confluence-data/<SYMBOL>_5min.csv.gz

Run:
    ALPACA_KEY_ID=... ALPACA_SECRET_KEY=... python confluence_data.py
Env:
    SYMBOLS   space-separated (default: the stocks traded in Nov 2026 + SPY/QQQ)
    START     first day, YYYY-MM-DD (default 2025-01-01)
    OUT_DIR   output folder
"""
import os
import sys
import time
from collections import defaultdict

import pandas as pd
import requests

ET = "America/New_York"
BARS_URL = "https://data.alpaca.markets/v2/stocks/bars"
DEFAULT = "NVDA ANT MU SNDK AMD PLTR GEV ORCL GOOG CVX WMT SPY QQQ"
SYMBOLS = os.environ.get("SYMBOLS", "").split() or DEFAULT.split()
START = pd.Timestamp(os.environ.get("START") or "2025-01-01", tz=ET)
END = pd.Timestamp.now(tz=ET).floor("D")
OUT_DIR = os.environ.get("OUT_DIR", "reports/analysis/confluence-data")
PRE_START, RTH_END = 4 * 60, 16 * 60          # 04:00 to 16:00 ET, in minutes


def headers():
    key, secret = os.environ.get("ALPACA_KEY_ID"), os.environ.get("ALPACA_SECRET_KEY")
    if not key or not secret:
        sys.exit("ALPACA_KEY_ID / ALPACA_SECRET_KEY are not set (add them as repository secrets).")
    return {"APCA-API-KEY-ID": key, "APCA-API-SECRET-KEY": secret}


def utc(ts):
    return pd.Timestamp(ts).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")


def download(sym, start, end, hdr):
    params = {"symbols": sym, "timeframe": "5Min", "start": utc(start), "end": utc(end),
              "limit": 10000, "adjustment": "split", "feed": "sip", "sort": "asc"}
    bars = []
    while True:
        r = None
        for _ in range(10):
            try:
                r = requests.get(BARS_URL, headers=hdr, params=params, timeout=60)
            except requests.RequestException:
                time.sleep(5)
                continue
            if r.status_code == 429:
                time.sleep(15)
                continue
            break
        if r is None or not r.ok:
            print(f"  {sym}: {r.status_code if r is not None else 'no connection'} "
                  f"{r.text[:200] if r is not None else ''}", flush=True)
            return bars
        js = r.json()
        bars.extend((js.get("bars") or {}).get(sym, []))
        if not js.get("next_page_token"):
            return bars
        params["page_token"] = js["next_page_token"]


def frame(bars):
    if not bars:
        return None
    df = pd.DataFrame(bars)
    df.index = pd.DatetimeIndex(pd.to_datetime(df["t"], utc=True)).tz_convert(ET)
    df = df.rename(columns={"o": "open", "h": "high", "l": "low", "c": "close",
                            "v": "volume", "vw": "vwap", "n": "trades"})
    cols = [c for c in ["open", "high", "low", "close", "volume", "vwap", "trades"] if c in df]
    df = df[cols]
    m = df.index.hour * 60 + df.index.minute
    df = df[(m >= PRE_START) & (m < RTH_END)]
    return df[~df.index.duplicated()].sort_index()


def main():
    hdr = headers()
    os.makedirs(OUT_DIR, exist_ok=True)
    edges = list(pd.date_range(START, END, freq="90D")) + [END]
    summary = []
    for sym in SYMBOLS:
        t0 = time.time()
        bars = []
        for a, b in zip(edges[:-1], edges[1:]):
            if b > a:
                bars.extend(download(sym.replace("-", "."), a, b, hdr))
        df = frame(bars)
        if df is None or not len(df):
            print(f"{sym}: no data", flush=True)
            summary.append(f"{sym}: no data")
            continue
        out = df.copy()
        out.index = out.index.strftime("%Y-%m-%d %H:%M")
        out.index.name = "time_et"
        out.to_csv(os.path.join(OUT_DIR, f"{sym}_5min.csv.gz"), float_format="%.4f")
        days = df.index.normalize().nunique()
        line = f"{sym}: {len(df)} bars, {days} days, {df.index[0].date()} to {df.index[-1].date()}"
        print(line + f" ({time.time() - t0:.0f}s)", flush=True)
        summary.append(line)
    with open(os.path.join(OUT_DIR, "summary.txt"), "w") as f:
        f.write(f"5-minute bars 04:00-16:00 ET, split-adjusted, SIP feed. Downloaded {pd.Timestamp.now(tz=ET):%Y-%m-%d %H:%M} ET\n")
        f.write("\n".join(summary) + "\n")


if __name__ == "__main__":
    main()
