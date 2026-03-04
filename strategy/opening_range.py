import logging
from datetime import datetime, time


logger = logging.getLogger(__name__)


class OpeningRange:
    def __init__(self, duration_minutes=15):
        """
        Calculate opening range (high and low) for the specified duration.
        
        Args:
            duration_minutes (int): Duration in minutes for the opening range calculation
        """
        self.duration_minutes = duration_minutes
        self.opening_high = None
        self.opening_low = None
        self.range_start_time = None
        self.range_end_time = None
        self.is_range_complete = False
        self.candles_in_range = []

    def is_market_open_time(self, timestamp):
        """
        Check if the given timestamp is during market hours.
        Assuming Indian market hours: 9:15 AM to 3:30 PM
        """
        market_open = time(9, 15)  # 9:15 AM
        market_close = time(15, 30)  # 3:30 PM
        
        current_time = timestamp.time()
        return market_open <= current_time <= market_close

    def should_start_range(self, timestamp):
        """
        Determine if we should start calculating the opening range.
        Start at market open (9:15 AM).
        """
        if not self.is_market_open_time(timestamp):
            return False
            
        market_open = time(9, 15)
        current_time = timestamp.time()
        
        # Start range at market open
        return current_time >= market_open and self.range_start_time is None

    def process_candle(self, candle):
        """
        Process a candle and update the opening range if within the time window.
        
        Args:
            candle (dict): Candle data with 'timestamp', 'high', 'low', 'open', 'close'
            
        Returns:
            dict: Opening range data if complete, None otherwise
        """
        if 'timestamp' not in candle:
            candle['timestamp'] = datetime.now()
            
        timestamp = candle['timestamp']
        
        # Check if we should start the range
        if self.should_start_range(timestamp):
            self.range_start_time = timestamp
            self.range_end_time = datetime.combine(
                timestamp.date(),
                time(9, 15 + self.duration_minutes)
            )
            logger.info(f"Starting opening range calculation from {self.range_start_time}")

        # If range not started or already complete, do nothing
        if self.range_start_time is None or self.is_range_complete:
            return None

        # Check if we're still within the opening range period
        if timestamp <= self.range_end_time:
            self.candles_in_range.append(candle)
            
            # Update opening high and low
            high = candle['high']
            low = candle['low']
            
            if self.opening_high is None or high > self.opening_high:
                self.opening_high = high
                
            if self.opening_low is None or low < self.opening_low:
                self.opening_low = low
                
            logger.debug(f"Updated opening range: High={self.opening_high}, Low={self.opening_low}")
            
        else:
            # Range period is complete
            if not self.is_range_complete:
                self.is_range_complete = True
                logger.info(
                    f"Opening range complete | "
                    f"High: {self.opening_high} | Low: {self.opening_low} | "
                    f"Range: {self.opening_high - self.opening_low:.2f}"
                )
                
                return {
                    'high': self.opening_high,
                    'low': self.opening_low,
                    'range': self.opening_high - self.opening_low,
                    'start_time': self.range_start_time,
                    'end_time': self.range_end_time,
                    'candles_count': len(self.candles_in_range)
                }
        
        return None

    def get_opening_high(self):
        """Get the opening range high."""
        return self.opening_high

    def get_opening_low(self):
        """Get the opening range low."""
        return self.opening_low

    def get_range_size(self):
        """Get the size of the opening range."""
        if self.opening_high is not None and self.opening_low is not None:
            return self.opening_high - self.opening_low
        return None

    def is_complete(self):
        """Check if the opening range calculation is complete."""
        return self.is_range_complete

    def reset(self):
        """Reset the opening range for a new day."""
        self.opening_high = None
        self.opening_low = None
        self.range_start_time = None
        self.range_end_time = None
        self.is_range_complete = False
        self.candles_in_range = []
        logger.info("Opening range reset for new session")
