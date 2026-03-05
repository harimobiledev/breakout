import pandas as pd


def calculate_opening_range(day_df):

    opening_candles = day_df[
        (day_df["date"].dt.time >= pd.to_datetime("09:15").time()) &
        (day_df["date"].dt.time <= pd.to_datetime("10:15").time())
    ]

    if opening_candles.empty:
        return None, None

    high = opening_candles["high"].max()
    low = opening_candles["low"].min()

    return high, low


if __name__ == "__main__":

    from data_loader import load_stock, filter_market_hours, group_by_day

    df = load_stock("RELIANCE")
    df = filter_market_hours(df)

    days = group_by_day(df)

    first_day = list(days.keys())[0]

    day_df = days[first_day]

    high, low = calculate_opening_range(day_df)

    print("Opening Range High:", high)
    print("Opening Range Low :", low)