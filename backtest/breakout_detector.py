import pandas as pd
from opening_range import calculate_opening_range
from data_loader import load_stock, filter_market_hours, group_by_day


def detect_breakout(day_df):

    or_high, _ = calculate_opening_range(day_df)

    if or_high is None:
        return None

    after_or = day_df[
        (day_df["date"].dt.time > pd.to_datetime("10:15").time())
    ].copy()

    after_or["avg_volume"] = after_or["volume"].rolling(20).mean()

    for _, row in after_or.iterrows():

        if row["close"] > or_high:

            # if row["volume"] > 1.0 * row["avg_volume"]:

                signal = {
                    "time": row["date"],
                    "entry_price": row["close"],
                    "volume_spike": row["volume"] / row["avg_volume"]
                }

                return signal

    return None

if __name__ == "__main__":

    df = load_stock("RELIANCE")
    df = filter_market_hours(df)

    days = group_by_day(df)

    first_day = list(days.keys())[0]

    signal = detect_breakout(days[first_day])

    print("Breakout Signal:", signal)