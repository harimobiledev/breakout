import pandas as pd
from breakout_detector import detect_breakout
from data_loader import load_stock, filter_market_hours, group_by_day


STOP = 0.004
TARGET = 0.008

def simulate_trade(day_df, signal):

    entry_price = signal["entry_price"]
    entry_time = signal["time"]

    stop = entry_price * (1 - STOP)
    target = entry_price * (1 + TARGET)

    exit_time_limit = pd.to_datetime("13:30").time()

    after_entry = day_df[day_df["date"] > entry_time]

    for _, row in after_entry.iterrows():

        # stop loss
        if row["low"] <= stop:
            return {
                "entry": entry_price,
                "exit": stop,
                "result": "stop_loss"
            }

        # target
        if row["high"] >= target:
            return {
                "entry": entry_price,
                "exit": target,
                "result": "target"
        }

        # time exit
        if row["date"].time() >= exit_time_limit:
            return {
                "entry": entry_price,
                "exit": row["close"],
                "result": "time_exit"
            }

    # fallback (rare case)
    last_close = day_df.iloc[-1]["close"]

    return {
        "entry": entry_price,
        "exit": last_close,
        "result": "eod_exit"
    }

if __name__ == "__main__":

    df = load_stock("RELIANCE")
    df = filter_market_hours(df)

    days = group_by_day(df)

    first_day = list(days.keys())[0]

    trade = simulate_trade(days[first_day])

    print(trade)