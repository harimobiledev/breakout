import logging


logger = logging.getLogger(__name__)


class BreakoutEngine:
    def __init__(self, opening_high):
        self.opening_high = opening_high
        self.triggered = False

    def process_candle(self, candle):

        if self.triggered:
            return None

        high = candle["high"]
        close = candle["close"]

        # Condition:
        # 1. Candle high breaks above range (intrabar detection)
        # 2. Candle closes above range (confirmation)

        if high > self.opening_high and close > self.opening_high:

            self.triggered = True

            logger.info(
                f"LONG BREAKOUT CONFIRMED | "
                f"Close:{close} > OpeningHigh:{self.opening_high}"
            )

            return {
                "type": "LONG",
                "entry": close
            }

        return None
    


if __name__ == "__main__":
    from data_engine.market_simulator import MarketSimulator
    from data_engine.candle_builder import CandleBuilder
    from strategy.opening_range import OpeningRange
    import time

    sim = MarketSimulator()
    builder = CandleBuilder(interval_minutes=1)  # faster testing
    or_calc = OpeningRange()

    breakout_engine = None

    while True:
        tick = sim.generate_tick()
        candle = builder.process_tick(tick)

        if candle:

            # Build opening range first
            result = or_calc.process_candle(candle)

            if result and not breakout_engine:
                breakout_engine = BreakoutEngine(result["high"])

            # After range locked, check breakout
            if breakout_engine:
                signal = breakout_engine.process_candle(candle)

                if signal:
                    print("SIGNAL GENERATED:", signal)

        time.sleep(0.3)