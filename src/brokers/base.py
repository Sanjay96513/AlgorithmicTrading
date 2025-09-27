from abc import ABC, abstractmethod

class Broker(ABC):
    @abstractmethod
    def connect(self):
        """Connect to the broker's API."""
        pass

    @abstractmethod
    def place_order(self, symbol, quantity, order_type, side):
        """Place an order."""
        pass

    @abstractmethod
    def get_portfolio(self):
        """Get the user's portfolio."""
        pass

    @abstractmethod
    def get_historical_data(self, symbol, interval, from_date, to_date):
        """Get historical market data."""
        pass

    @abstractmethod
    def get_live_data(self, symbol):
        """Get live market data."""
        pass