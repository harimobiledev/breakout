import os
import requests
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

if not ACCESS_TOKEN:
    raise ValueError("ACCESS_TOKEN not found in .env")

headers = {
    "Authorization": f"Bearer eyJ0eXAiOiJKV1QiLCJrZXlfaWQiOiJza192MS4wIiwiYWxnIjoiSFMyNTYifQ.eyJzdWIiOiI1OENOOFEiLCJqdGkiOiI2OWE2YWQzOWFmYzBjZDY5YWZlZTEwMWIiLCJpc011bHRpQ2xpZW50IjpmYWxzZSwiaXNQbHVzUGxhbiI6ZmFsc2UsImlhdCI6MTc3MjUzMTAwMSwiaXNzIjoidWRhcGktZ2F0ZXdheS1zZXJ2aWNlIiwiZXhwIjoxNzcyNTc1MjAwfQ.c7zbsc7vydfeKAaN6B28PdmH-idISpbQN_teDLqntuM",
    "Accept": "application/json"
}

# Test: last 5 days 5-minute candles for Nifty
url = "https://api.upstox.com/v2/historical-candle/NSE_INDEX|Nifty%2050/1minute/2024-12-20/2024-12-15"

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print(response.text)