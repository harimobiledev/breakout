import time
import random
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

class MarketSimulator:
    def __init__(self, start_price=1000):
        self.price = start_price
        self.regime = "SIDEWAYS"
        self.volume = 1000

    def change_regime(self):
        self.regime = random.choice([
            "TREND_UP",
            "TREND_DOWN",
            "SIDEWAYS",
            "BREAKOUT"
        ])
        logger.warning(f"Regime switched → {self.regime}")

    def generate_tick(self):

        # randomly change regime
        if random.random() < 0.01:
            self.change_regime()

        if self.regime == "TREND_UP":
            self.price += random.uniform(0.1, 0.6)

        elif self.regime == "TREND_DOWN":
            self.price -= random.uniform(0.1, 0.6)

        elif self.regime == "SIDEWAYS":
            self.price += random.uniform(-0.2, 0.2)

        elif self.regime == "BREAKOUT":
            self.price += random.uniform(1, 3)

        # simulate bid ask
        spread = random.uniform(0.01, 0.05)
        bid = self.price - spread
        ask = self.price + spread

        # simulate volume spike during breakout
        if self.regime == "BREAKOUT":
            self.volume = random.randint(5000, 15000)
        else:
            self.volume = random.randint(500, 2000)

        return {
            "ltp": round(self.price, 2),
            "bid": round(bid, 2),
            "ask": round(ask, 2),
            "volume": self.volume,
            "regime": self.regime
        }


def run_simulator():
    sim = MarketSimulator()

    logger.info("Starting Market Simulator")

    while True:
        tick = sim.generate_tick()

        logger.info(
            f"LTP:{tick['ltp']} | "
            f"Bid:{tick['bid']} | "
            f"Ask:{tick['ask']} | "
            f"Vol:{tick['volume']} | "
            f"{tick['regime']}"
        )

        time.sleep(0.3)  # tick speed


if __name__ == "__main__":
    run_simulator()