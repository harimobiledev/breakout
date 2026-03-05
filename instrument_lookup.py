import pandas as pd

# Load instrument list once
df = pd.read_parquet("data/instruments/zerodha_instruments.parquet")

indices = df[df["exchange"] == "NSE_INDEX"]

print(indices[["tradingsymbol","instrument_token"]].head(30))

def get_token(symbol, exchange=None):

    if exchange:
        result = df[
            (df["tradingsymbol"].str.contains(symbol, case=False, na=False))
            & (df["exchange"] == exchange)
        ]
    else:
        result = df[df["tradingsymbol"].str.contains(symbol, case=False, na=False)]

    if result.empty:
        print(f"Token not found for {symbol}")
        return None

    token = result.iloc[0]["instrument_token"]
    print(result[["tradingsymbol","instrument_token"]].head(1))

    return token


if __name__ == "__main__":
    # Test examples
    get_token("RELIANCE", "NSE_INDEX")
    get_token("IT", "NSE_INDEX")