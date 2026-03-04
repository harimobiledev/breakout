from kiteconnect import KiteConnect
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ZERODHA_API_KEY")
API_SECRET = os.getenv("ZERODHA_API_SECRET")

kite = KiteConnect(api_key=API_KEY)

request_token = input("Enter request token: ")

data = kite.generate_session(request_token, api_secret=API_SECRET)

access_token = data["access_token"]

print("Access Token:", access_token)