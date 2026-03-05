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


def download_in_chunks(instrument_token, start_date, end_date):
    all_data = []

    current_start = start_date

    while current_start < end_date:
        current_end = min(current_start + datetime.timedelta(days=90), end_date)

        print(f"Fetching {current_start.date()} to {current_end.date()}")

        data = kite.historical_data(
            instrument_token=instrument_token,
            from_date=current_start,
            to_date=current_end,
            interval="5minute"
        )

        all_data.extend(data)

        current_start = current_end + datetime.timedelta(days=1)

        time.sleep(0.5)  # avoid rate limit

    df = pd.DataFrame(all_data)
    return df


if __name__ == "__main__":

    file_path = "nifty_3yr.parquet"

    if os.path.exists(file_path):
        print("Loading existing data from disk...")
        df = pd.read_parquet(file_path)
    else:
        print("Downloading 3 years of data...")

        NIFTY_TOKEN = 256265

        start_date = datetime.datetime(2022, 1, 1)
        end_date = datetime.datetime(2024, 12, 31)

        df = download_in_chunks(NIFTY_TOKEN, start_date, end_date)

        df.to_parquet(file_path)
        print("Saved successfully.")

    print("Total rows:", len(df))