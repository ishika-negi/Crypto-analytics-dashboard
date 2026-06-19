import os
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
import schedule
import time

# ----------------------
# Load env
# ----------------------
load_dotenv()

API_KEY = os.getenv("COINGECKO_API_KEY")
DB_URL = f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"

engine = create_engine(DB_URL)

# ----------------------
# Coins list (START SMALL → SCALE LATER)
# ----------------------
COINS = [
    "bitcoin", "ethereum", "solana", "cardano", "dogecoin",
    "ripple", "polkadot", "litecoin", "chainlink", "tron",
    "avalanche-2", "stellar", "monero", "ethereum-classic",
    "aptos", "near", "arbitrum", "optimism", "cosmos",
    "uniswap"
]

# ----------------------
# API endpoint
# ----------------------
url = "https://api.coingecko.com/api/v3/simple/price"

headers = {
    "x-cg-demo-api-key": API_KEY
}

# ----------------------
# FETCH FUNCTION
# ----------------------
def fetch_and_store():
    print(f"\n🚀 Fetching data at {datetime.now()}")

    params = {
        "ids": ",".join(COINS),
        "vs_currencies": "usd",
        "include_market_cap": "true",
        "include_24hr_vol": "true"
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        print("❌ API Error:", response.text)
        return

    data = response.json()

    # ----------------------
    # BUILD ROWS
    # ----------------------
    rows = []

    for coin in COINS:
        if coin in data:
            rows.append({
                "coin_id": coin,
                "coin_name": coin,
                "symbol": coin[:3].upper(),
                "current_price": data[coin].get("usd"),
                "market_cap": data[coin].get("usd_market_cap"),
                "total_volume": data[coin].get("usd_24h_vol"),
                "timestamp": datetime.now()
            })

    df = pd.DataFrame(rows)

    # CLEANING
    df["current_price"] = pd.to_numeric(df["current_price"], errors="coerce")
    df["market_cap"] = pd.to_numeric(df["market_cap"], errors="coerce")
    df["total_volume"] = pd.to_numeric(df["total_volume"], errors="coerce")

    df = df.dropna(subset=["current_price"])
    df = df[df["current_price"] > 0]
    df["timestamp"] = datetime.now()

    # ✅ THIS MUST ALIGN WITH ABOVE BLOCK
    df.to_sql(
        "price_history",
        engine,
        if_exists="append",
        index=False
    )
    print("📊 History inserted:", len(df), "rows")

    # ----------------------
    # 2. Upsert latest table
    # ----------------------
    with engine.begin() as conn:
        for _, row in df.iterrows():
            conn.execute(
                text("""
                    INSERT INTO latest_prices (
                        coin_id, coin_name, symbol,
                        current_price, market_cap,
                        total_volume, timestamp
                    )
                    VALUES (
                        :coin_id, :coin_name, :symbol,
                        :current_price, :market_cap,
                        :total_volume, :timestamp
                    )
                    ON CONFLICT (coin_id)
                    DO UPDATE SET
                        current_price = EXCLUDED.current_price,
                        market_cap = EXCLUDED.market_cap,
                        total_volume = EXCLUDED.total_volume,
                        timestamp = EXCLUDED.timestamp
                """),
                row.to_dict()
            )

    print("⚡ Latest prices updated")


# ----------------------
# SCHEDULER
# ----------------------
schedule.every(2).minutes.do(fetch_and_store)

print("🔥 Crypto pipeline started... running every 2 minutes")

while True:
    schedule.run_pending()
    time.sleep(1)