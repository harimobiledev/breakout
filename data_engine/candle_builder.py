import datetime
import logging


logger = logging.getLogger(__name__)


class CandleBuilder:
    def __init__(self, interval_minutes=1):
        self.interval = interval_minutes
        self.current_candle = None

    def _get_bucket_time(self, timestamp):
        minute = (timestamp.minute // self.interval) * self.interval
        return timestamp.replace(minute=minute, second=0, microsecond=0)

    def process_tick(self, tick):

        now = datetime.datetime.now()
        bucket = self._get_bucket_time(now)

        price = tick["ltp"]
        volume = tick["volume"]

        # start new candle
        if not self.current_candle:
            self.current_candle = {
                "start": bucket,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": volume
            }
            return None

        # candle rollover
        if bucket != self.current_candle["start"]:
            finished = self.current_candle

            self.current_candle = {
                "start": bucket,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": volume
            }

            return finished

        # update current candle
        self.current_candle["high"] = max(self.current_candle["high"], price)
        self.current_candle["low"] = min(self.current_candle["low"], price)
        self.current_candle["close"] = price
        self.current_candle["volume"] += volume

        return None


# ---------------- Test Runner ---------------- #

if __name__ == "__main__":
    from market_simulator import MarketSimulator
    import time

    sim = MarketSimulator()
    builder = CandleBuilder()

    while True:
        tick = sim.generate_tick()
        candle = builder.process_tick(tick)

        if candle:
            logger.info(
                f"Candle | {candle['start']} | "
                f"O:{candle['open']} "
                f"H:{candle['high']} "
                f"L:{candle['low']} "
                f"C:{candle['close']} "
                f"V:{candle['volume']}"
            )

        time.sleep(0.3)