"""
Fyers API Authentication Helper
Run this once to generate access token. Token is valid for one trading day.
"""

import os
import json
from pathlib import Path
from fyers_apiv3 import fyersModel

# --- Config ---
# Set these in environment variables or edit directly (not recommended for secret_key)
CLIENT_ID = os.environ.get("FYERS_APP_ID", "YOUR_APP_ID-100")
SECRET_KEY = os.environ.get("FYERS_SECRET_KEY", "")
REDIRECT_URI = "https://trade.fyers.in/api-login/redirect-uri/redirect"

TOKEN_PATH = Path(__file__).parent.parent / "data" / ".fyers_token.json"


def generate_auth_url():
    """Step 1: Generate the auth URL. Open this in browser and login."""
    session = fyersModel.SessionModel(
        client_id=CLIENT_ID,
        secret_key=SECRET_KEY,
        redirect_uri=REDIRECT_URI,
        response_type="code",
        grant_type="authorization_code",
    )
    auth_url = session.generate_authcode()
    print(f"\n1. Open this URL in your browser:\n   {auth_url}")
    print(f"\n2. Login with your Fyers credentials.")
    print(f"\n3. After redirect, copy the 'auth_code' from the URL bar.")
    print(f"   It looks like: https://trade.fyers.in/...?auth_code=XXXXX&...")
    return session


def generate_token(auth_code: str):
    """Step 2: Exchange auth_code for access token."""
    session = fyersModel.SessionModel(
        client_id=CLIENT_ID,
        secret_key=SECRET_KEY,
        redirect_uri=REDIRECT_URI,
        response_type="code",
        grant_type="authorization_code",
    )
    session.set_token(auth_code)
    response = session.generate_token()

    if "access_token" in response:
        token_data = {
            "access_token": response["access_token"],
            "client_id": CLIENT_ID,
        }
        TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(TOKEN_PATH, "w") as f:
            json.dump(token_data, f)
        print(f"\nToken saved to {TOKEN_PATH}")
        print("Token is valid for today's session only. Re-run tomorrow.")
        return response["access_token"]
    else:
        print(f"\nError generating token: {response}")
        return None


def load_token() -> str | None:
    """Load saved access token."""
    if TOKEN_PATH.exists():
        with open(TOKEN_PATH, "r") as f:
            data = json.load(f)
        return data.get("access_token")
    return None


if __name__ == "__main__":
    print("=== Fyers Authentication ===\n")

    if not SECRET_KEY:
        print("Set FYERS_APP_ID and FYERS_SECRET_KEY environment variables first.")
        print("  export FYERS_APP_ID='your_app_id-100'")
        print("  export FYERS_SECRET_KEY='your_secret_key'")
        exit(1)

    session = generate_auth_url()

    auth_code = input("\nPaste the auth_code here: ").strip()
    if auth_code:
        generate_token(auth_code)
