from market_scanner import prepare_stock_data, scan_day
from trade_simulator import simulate_trade
from index_filter import get_nifty_data
import matplotlib.pyplot as plt

START_CAPITAL = 200000
TRADE_CAPITAL = 100000


def run_backtest():

    stock_data = prepare_stock_data()
    nifty_data = get_nifty_data()
    sample_stock = list(stock_data.keys())[0]
    trading_days = sorted(stock_data[sample_stock].keys())

    capital = START_CAPITAL

    trades = []

    for day in trading_days:

        signal = scan_day(day, stock_data, nifty_data)

        if not signal:
            continue

        stock = signal["stock"]

        trade = simulate_trade(stock_data[stock][day], signal)

        if not trade:
            continue

        pnl_pct = (trade["exit"] - trade["entry"]) / trade["entry"]

        pnl = TRADE_CAPITAL * pnl_pct

        capital += pnl

        trade_record = {
            "day": day,
            "stock": stock,
            "entry": trade["entry"],
            "exit": trade["exit"],
            "pnl": pnl,
            "capital": capital,
            "result": trade["result"]
        }

        trades.append(trade_record)

    return trades


if __name__ == "__main__":

    trades = run_backtest()

    print("Total Trades:", len(trades))

    wins = sum(1 for t in trades if t["pnl"] > 0)

    print("Win Rate:", wins / len(trades))

    print("Final Capital:", trades[-1]["capital"])

    dates = [t["day"] for t in trades]
    capitals = [t["capital"] for t in trades]

    plt.plot(dates, capitals)

    plt.figure(figsize=(12,6))
    plt.plot(capitals)
    plt.title("Equity Curve")
    plt.xlabel("Trade Number")
    plt.ylabel("Capital")
    plt.grid(True)

    plt.show()