from fyers_apiv3 import fyersModel
from ..config import config
from .base import Broker

class FyersBroker(Broker):
    def __init__(self):
        self.app_id = config.FYERS_APP_ID
        self.access_token = config.FYERS_ACCESS_TOKEN
        self.api = None

    def connect(self):
        """
        Connects to the Fyers API using a pre-generated access token.
        """
        if not self.access_token or self.access_token == "YOUR_ACCESS_TOKEN":
            raise ValueError("Fyers access token is not configured. Please generate a token and set it in the environment variables.")

        self.api = fyersModel.FyersModel(client_id=self.app_id, token=self.access_token)

        # Verify the connection by making a call to get_profile
        try:
            profile = self.api.get_profile()
            if profile.get("s") == "error":
                 raise ConnectionError(f"Failed to connect to Fyers API: {profile.get('message')}")
            print("Successfully connected to Fyers API.")
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Fyers API: {e}")

    def place_order(self, symbol, quantity, order_type, side):
        """
        Places an order with Fyers.
        """
        if not self.api:
            raise ConnectionError("Not connected to Fyers API. Call connect() first.")

        data = {
            "symbol": symbol,
            "qty": quantity,
            "type": order_type,
            "side": side,
            "productType": "INTRADAY",
            "limitPrice": 0,
            "stopPrice": 0,
            "validity": "DAY",
            "disclosedQty": 0,
            "offlineOrder": "False",
        }
        return self.api.place_order(data=data)

    def get_portfolio(self):
        """
        Retrieves the user's portfolio from Fyers.
        """
        if not self.api:
            raise ConnectionError("Not connected to Fyers API. Call connect() first.")

        return self.api.get_holdings()

    def get_historical_data(self, symbol, interval, from_date, to_date):
        """
        Retrieves historical market data from Fyers.
        """
        if not self.api:
            raise ConnectionError("Not connected to Fyers API. Call connect() first.")

        data = {
            "symbol": symbol,
            "resolution": interval,
            "date_format": "1",
            "range_from": from_date,
            "range_to": to_date,
            "cont_flag": "1"
        }
        return self.api.history(data=data)

    def get_live_data(self, symbol):
        """
        Retrieves live market data (quotes) from Fyers.
        """
        if not self.api:
            raise ConnectionError("Not connected to Fyers API. Call connect() first.")

        data = {
            "symbols": symbol
        }
        return self.api.quotes(data=data)