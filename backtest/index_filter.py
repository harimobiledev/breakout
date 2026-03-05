from data_loader import load_stock, filter_market_hours, group_by_day
import pandas as pd


def get_nifty_data():

    df = load_stock("NIFTY50")
    df = filter_market_hours(df)

    return group_by_day(df)


def nifty_is_bullish(day, time, nifty_data):

    if day not in nifty_data:
        return False

    day_df = nifty_data[day]

    opening = day_df[
        (day_df["date"].dt.time >= pd.to_datetime("09:15").time()) &
        (day_df["date"].dt.time <= pd.to_datetime("09:25").time())
    ]

    if opening.empty:
        return False

    or_high = opening["high"].max()

    current = day_df[day_df["date"] <= time]

    if current.empty:
        return False

    last_price = current.iloc[-1]["close"]

    return last_price > or_high