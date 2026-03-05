import pandas as pd
from pathlib import Path


STOCK_PATH = Path("data/stocks")
INDEX_PATH = Path("data/index")


def load_stock(symbol):

    stock_file = STOCK_PATH / f"{symbol}.parquet"
    index_file = INDEX_PATH / f"{symbol}.parquet"

    if stock_file.exists():
        file_path = stock_file
    elif index_file.exists():
        file_path = index_file
    else:
        raise FileNotFoundError(f"{symbol} data not found")

    df = pd.read_parquet(file_path)

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    return df


def filter_market_hours(df):

    df = df.set_index("date")

    df = df.between_time("09:15", "15:30")

    df = df.reset_index()

    return df


def group_by_day(df):

    df["day"] = df["date"].dt.date

    return dict(tuple(df.groupby("day")))


if __name__ == "__main__":

    symbol = "RELIANCE"

    df = load_stock(symbol)

    df = filter_market_hours(df)

    days = group_by_day(df)

    print(f"Loaded {symbol}")
    print(f"Total trading days: {len(days)}")

    first_day = list(days.keys())[0]

    print("First trading day:", first_day)
    print(days[first_day].head())