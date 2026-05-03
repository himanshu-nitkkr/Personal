"""
Fetch historical India VIX data from Fyers API.
Downloads daily candles for the backtest period.
Saves as CSV in data/vix/
"""

import os
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from fyers_apiv3 import fyersModel

from fyers_auth import load_token

# --- Config ---
CLIENT_ID = os.environ.get("FYERS_APP_ID", "XN24771-100")
DATA_DIR = Path(__file__).parent.parent / "data" / "vix"

START_DATE = "2023-01-01"
END_DATE = "2025-12-31"

VIX_SYMBOL = "NSE:INDIAVIX-INDEX"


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


def main():
    print("India VIX Historical Data Fetcher")
    print(f"Period: {START_DATE} to {END_DATE}")

    fyers = get_fyers_client()

    data = {
        "symbol": VIX_SYMBOL,
        "resolution": "1D",
        "date_format": "1",
        "range_from": START_DATE,
        "range_to": END_DATE,
        "cont_flag": "1",
    }

    print("Fetching VIX daily data...", end=" ")
    response = fyers.history(data=data)

    if response.get("s") != "ok":
        print(f"\nAPI error: {response.get('message', response)}")
        return

    candles = response.get("candles", [])
    if not candles:
        print("No data returned!")
        return

    df = pd.DataFrame(candles, columns=["timestamp", "open", "high", "low", "close", "volume"])
    df["datetime"] = pd.to_datetime(df["timestamp"], unit="s")
    df = df.sort_values("datetime").reset_index(drop=True)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_DIR / "india_vix_daily.csv"
    df.to_csv(output_path, index=False)
    print(f"got {len(df)} days")
    print(f"Saved to {output_path}")
    print(f"VIX range: {df['close'].min():.2f} - {df['close'].max():.2f}")


if __name__ == "__main__":
    main()
