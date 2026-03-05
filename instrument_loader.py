from kiteconnect import KiteConnect
import os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

API_KEY = os.getenv("ZERODHA_API_KEY")
ACCESS_TOKEN = os.getenv("ZERODHA_ACCESS_TOKEN")

kite = KiteConnect(api_key=API_KEY)
kite.set_access_token(ACCESS_TOKEN)

print("Downloading Zerodha instrument list...")

instruments = kite.instruments()

df = pd.DataFrame(instruments)
df['expiry'] = df['expiry'].astype(str)

os.makedirs("data/instruments", exist_ok=True)

file_path = "data/instruments/zerodha_instruments.parquet"

df.to_parquet(file_path)

print("Saved instrument list.")
print("Total instruments:", len(df))

print("\nSample:")
print(df[['tradingsymbol','instrument_token','exchange']].head(10))