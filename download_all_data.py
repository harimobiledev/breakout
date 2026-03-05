from kiteconnect import KiteConnect
import os
from dotenv import load_dotenv
import pandas as pd
import datetime
import time

from universe import INDEX, STOCKS

load_dotenv()

API_KEY = os.getenv("ZERODHA_API_KEY")
ACCESS_TOKEN = os.getenv("ZERODHA_ACCESS_TOKEN")

kite = KiteConnect(api_key=API_KEY)
kite.set_access_token(ACCESS_TOKEN)

instruments = pd.read_parquet("data/instruments/zerodha_instruments.parquet")


def get_token(symbol):
    result = instruments[
        (instruments["tradingsymbol"] == symbol)
        & (instruments["exchange"] == "NSE")
    ]

    if result.empty:
        print(f"Token not found for {symbol}")
        return None

    return result.iloc[0]["instrument_token"]


def download_chunks(token, start_date, end_date):

    all_data = []
    current = start_date

    while current < end_date:

        chunk_end = min(current + datetime.timedelta(days=90), end_date)

        print(f"Fetching {current.date()} → {chunk_end.date()}")

        data = kite.historical_data(
            instrument_token=token,
            from_date=current,
            to_date=chunk_end,
            interval="5minute"
        )

        all_data.extend(data)

        current = chunk_end + datetime.timedelta(days=1)

        time.sleep(0.4)

    return pd.DataFrame(all_data)


def save_data(df, path):

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    df.to_parquet(path)


def download_index():

    os.makedirs("data/index", exist_ok=True)

    for name, token in INDEX.items():

        path = f"data/index/{name}.parquet"

        if os.path.exists(path):
            print(f"{name} already exists")
            continue

        print(f"\nDownloading index {name}")

        df = download_chunks(
            token,
            datetime.datetime(2022,1,1),
            datetime.datetime(2024,12,31)
        )

        save_data(df, path)

        print(f"{name} saved")


def download_stocks():

    os.makedirs("data/stocks", exist_ok=True)

    for stock in STOCKS:

        path = f"data/stocks/{stock}.parquet"

        if os.path.exists(path):
            print(f"{stock} already exists")
            continue

        token = get_token(stock)

        if not token:
            continue

        print(f"\nDownloading {stock}")

        df = download_chunks(
            token,
            datetime.datetime(2022,1,1),
            datetime.datetime(2024,12,31)
        )

        save_data(df, path)

        print(f"{stock} saved")


if __name__ == "__main__":

    download_index()
    download_stocks()

    print("\nAll downloads completed")