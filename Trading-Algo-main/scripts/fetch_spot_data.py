"""
Fetch historical Nifty 50 spot candle data from Fyers API.
Downloads 5m, 15m, 1hr, and daily candles for the backtest period.
Saves as CSV files in data/spot/
"""

import os
import time
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from fyers_apiv3 import fyersModel

from fyers_auth import load_token

# --- Config ---
CLIENT_ID = os.environ.get("FYERS_APP_ID", "XN24771-100")
DATA_DIR = Path(__file__).parent.parent / "data" / "spot"

# Backtest period
START_DATE = "2023-01-01"
END_DATE = "2025-12-31"

# Symbols
NIFTY_SYMBOL = "NSE:NIFTY50-INDEX"

# Fyers resolution codes
RESOLUTIONS = {
    "5m": "5",
    "15m": "15",
    "1hr": "60",
    "daily": "1D",
}

# Fyers API returns max 100 days of intraday data per request
# Use smaller chunks to be safe
CHUNK_DAYS = {
    "5m": 60,       # ~60 days per request for 5m
    "15m": 90,      # ~90 days per request for 15m
    "1hr": 100,     # ~100 days per request for 1hr
    "daily": 365,   # full year for daily
}


def get_fyers_client() -> fyersModel.FyersModel:
    """Initialize Fyers API client with saved token."""
    token = load_token()
    if not token:
        raise RuntimeError(
            "No access token found. Run fyers_auth.py first to authenticate."
        )
    return fyersModel.FyersModel(
        client_id=CLIENT_ID,
        token=token,
        is_async=False,
        log_path="",
    )


def fetch_candles(
    fyers: fyersModel.FyersModel,
    symbol: str,
    resolution: str,
    start: str,
    end: str,
) -> pd.DataFrame:
    """Fetch candle data for a date range. Returns DataFrame."""
    data = {
        "symbol": symbol,
        "resolution": resolution,
        "date_format": "1",
        "range_from": start,
        "range_to": end,
        "cont_flag": "1",
    }

    response = fyers.history(data=data)

    if response.get("s") != "ok":
        print(f"  API error: {response.get('message', response)}")
        return pd.DataFrame()

    candles = response.get("candles", [])
    if not candles:
        print(f"  No data returned for {start} to {end}")
        return pd.DataFrame()

    df = pd.DataFrame(candles, columns=["timestamp", "open", "high", "low", "close", "volume"])
    df["datetime"] = pd.to_datetime(df["timestamp"], unit="s")
    df = df.sort_values("datetime").reset_index(drop=True)

    return df


def fetch_and_save(resolution_name: str):
    """Fetch full backtest period for a given resolution and save to CSV."""
    print(f"\n{'='*50}")
    print(f"Fetching {resolution_name} candles: {START_DATE} to {END_DATE}")
    print(f"{'='*50}")

    fyers = get_fyers_client()
    resolution = RESOLUTIONS[resolution_name]
    chunk_days = CHUNK_DAYS[resolution_name]

    all_data = []
    current_start = datetime.strptime(START_DATE, "%Y-%m-%d")
    end_date = datetime.strptime(END_DATE, "%Y-%m-%d")

    while current_start < end_date:
        current_end = min(current_start + timedelta(days=chunk_days), end_date)
        start_str = current_start.strftime("%Y-%m-%d")
        end_str = current_end.strftime("%Y-%m-%d")

        print(f"  Fetching {start_str} to {end_str}...", end=" ")

        df = fetch_candles(fyers, NIFTY_SYMBOL, resolution, start_str, end_str)

        if not df.empty:
            all_data.append(df)
            print(f"got {len(df)} candles")
        else:
            print("no data")

        current_start = current_end + timedelta(days=1)

        # Rate limiting - be gentle with the API
        time.sleep(0.5)

    if not all_data:
        print(f"No data fetched for {resolution_name}!")
        return

    # Combine and deduplicate
    combined = pd.concat(all_data, ignore_index=True)
    combined = combined.drop_duplicates(subset=["timestamp"]).sort_values("datetime").reset_index(drop=True)

    # Save
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_DIR / f"nifty50_{resolution_name}.csv"
    combined.to_csv(output_path, index=False)
    print(f"\nSaved {len(combined)} candles to {output_path}")


def main():
    print("Nifty 50 Historical Data Fetcher")
    print(f"Period: {START_DATE} to {END_DATE}")
    print(f"Output: {DATA_DIR}")

    for res_name in RESOLUTIONS:
        fetch_and_save(res_name)

    print("\n\nDone! All spot data downloaded.")


if __name__ == "__main__":
    main()
