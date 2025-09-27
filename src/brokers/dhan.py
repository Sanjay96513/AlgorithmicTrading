import json
from dhanhq import dhanhq
from ..config import config
from .base import Broker

class DhanBroker(Broker):
    def __init__(self):
        self.client_id = config.DHAN_CLIENT_ID
        self.access_token = config.DHAN_ACCESS_TOKEN
        self.api = None

    def connect(self):
        """
        Connects to the DhanHQ API.
        """
        if not self.client_id or self.client_id == "YOUR_CLIENT_ID":
            raise ValueError("DhanHQ client ID is not configured.")
        if not self.access_token or self.access_token == "YOUR_ACCESS_TOKEN":
            raise ValueError("DhanHQ access token is not configured.")

        self.api = dhanhq(self.client_id, self.access_token)

        # Verify connection by fetching fund limits
        try:
            fund_limits = self.api.get_fund_limits()
            if fund_limits.get('status') == 'failure':
                 raise ConnectionError(f"Failed to connect to DhanHQ API: {fund_limits.get('remarks', {}).get('error_description', 'Unknown error')}")
            print("Successfully connected to DhanHQ API.")
        except Exception as e:
            raise ConnectionError(f"Failed to connect to DhanHQ API: {e}")

    def place_order(self, symbol, quantity, order_type, side):
        """
        Places an order with DhanHQ.
        NOTE: This is a prototype implementation. DhanHQ requires a numerical `security_id`
              which needs to be fetched from a scrip master. Using the `symbol` as a
              placeholder will likely fail.
        """
        if not self.api:
            raise ConnectionError("Not connected to DhanHQ API. Call connect() first.")

        transaction_type_map = {"BUY": "BUY", "SELL": "SELL"}
        order_type_map = {"MARKET": "MARKET", "LIMIT": "LIMIT"}

        return self.api.place_order(
            security_id=symbol,  # This MUST be a valid security_id from DhanHQ
            exchange_segment='NSE_EQ',
            transaction_type=transaction_type_map.get(side.upper()),
            quantity=quantity,
            order_type=order_type_map.get(order_type.upper()),
            product_type='INTRADAY',
            price=0  # For LIMIT orders, price should be > 0
        )

    def get_portfolio(self):
        """
        Retrieves the user's portfolio (holdings) from DhanHQ.
        """
        if not self.api:
            raise ConnectionError("Not connected to DhanHQ API. Call connect() first.")
        return self.api.get_holdings()

    def get_historical_data(self, symbol, interval, from_date, to_date):
        """
        Retrieves historical market data from DhanHQ.
        NOTE: DhanHQ's historical API provides 1-minute data. The `interval` parameter
              is not used in this implementation. A valid `security_id` is required.
        """
        if not self.api:
            raise ConnectionError("Not connected to DhanHQ API. Call connect() first.")

        return self.api.historical_data(
            symbol=symbol, # This MUST be a valid security_id from DhanHQ
            exchange_segment='NSE_EQ',
            instrument_type='EQUITY',
            from_date=from_date,  # YYYY-MM-DD
            to_date=to_date  # YYYY-MM-DD
        )

    def get_live_data(self, symbol):
        """
        Retrieves live market data (quotes) from DhanHQ.
        NOTE: This requires a valid `security_id`, not a trading symbol.
        """
        if not self.api:
            raise ConnectionError("Not connected to DhanHQ API. Call connect() first.")

        securities = [('NSE_EQ', symbol)] # This MUST be a valid security_id from DhanHQ
        jData = json.dumps(securities)
        return self.api.get_quotes(jData)