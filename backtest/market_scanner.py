import sys
import os

# allow imports from project root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from universe import STOCKS
from data_loader import load_stock, filter_market_hours, group_by_day
from breakout_detector import detect_breakout
from index_filter import nifty_is_bullish


def prepare_stock_data():

    stock_data = {}

    for stock in STOCKS:

        df = load_stock(stock)

        if df is None:
            continue

        df = filter_market_hours(df)

        stock_data[stock] = group_by_day(df)

    return stock_data


def scan_day(day, stock_data, nifty_data):

    signals = []

    for stock, days in stock_data.items():

        if day not in days:
            continue

        day_df = days[day]

        signal = detect_breakout(day_df)

        if signal:

            # Apply NIFTY bullish filter
            # if not nifty_is_bullish(day, signal["time"], nifty_data):
            #     continue

            signal["stock"] = stock
            signals.append(signal)

    if not signals:
        return None

    # choose best signal by highest volume spike
    best = max(signals, key=lambda x: x["volume_spike"])

    return best


if __name__ == "__main__":

    from index_filter import get_nifty_data

    stock_data = prepare_stock_data()
    nifty_data = get_nifty_data()

    sample_stock = list(stock_data.keys())[0]
    sample_day = list(stock_data[sample_stock].keys())[0]

    best_trade = scan_day(sample_day, stock_data, nifty_data)

    print("Best trade candidate:")
    print(best_trade)