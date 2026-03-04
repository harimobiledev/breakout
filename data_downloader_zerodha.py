from kiteconnect import KiteConnect
import os
from dotenv import load_dotenv
import pandas as pd
import datetime
import time

load_dotenv()

API_KEY = os.getenv("ZERODHA_API_KEY")
ACCESS_TOKEN = os.getenv("ZERODHA_ACCESS_TOKEN")

kite = KiteConnect(api_key=API_KEY)
kite.set_access_token(ACCESS_TOKEN)


def download_5min_data(instrument_token, from_date, to_date):
    print(f"Downloading {instrument_token} from {from_date} to {to_date}")

    data = kite.historical_data(
        instrument_token=instrument_token,
        from_date=from_date,
        to_date=to_date,
        interval="5minute"
    )

    df = pd.DataFrame(data)

    return df


import os

if __name__ == "__main__":

    file_path = "nifty_5min_sample.parquet"

    if os.path.exists(file_path):
        print("Loading existing data from disk...")
        df = pd.read_parquet(file_path)
    else:
        print("Downloading data from Zerodha...")
        NIFTY_TOKEN = 256265

        from_date = datetime.datetime(2024, 1, 1)
        to_date = datetime.datetime(2024, 3, 31)

        df = download_5min_data(NIFTY_TOKEN, from_date, to_date)
        df.to_parquet(file_path)
        print("Saved successfully.")

    print(df.head())
    print("Total rows:", len(df))

    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')

    print("Time difference check:")
    print(df['date'].diff().value_counts().head())