import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.brokers.fyers import FyersBroker
from src.brokers.dhan import DhanBroker
from src.config import config

def test_broker_connections():
    """
    A utility script to test the connection to the Fyers and DhanHQ APIs.
    """
    print("--- Testing Fyers Connection ---")
    try:
        # To test a real connection, set the FYERS_APP_ID and FYERS_ACCESS_TOKEN
        # environment variables with your actual credentials.
        if config.FYERS_ACCESS_TOKEN == "YOUR_ACCESS_TOKEN":
            print("Skipping Fyers connection test: FYERS_ACCESS_TOKEN is not set.")
        else:
            fyers_broker = FyersBroker()
            fyers_broker.connect()
    except Exception as e:
        print(f"Fyers connection failed: {e}")

    print("\n--- Testing DhanHQ Connection ---")
    try:
        # To test a real connection, set the DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN
        # environment variables with your actual credentials.
        if config.DHAN_CLIENT_ID == "YOUR_CLIENT_ID" or config.DHAN_ACCESS_TOKEN == "YOUR_ACCESS_TOKEN":
            print("Skipping DhanHQ connection test: DHAN_CLIENT_ID or DHAN_ACCESS_TOKEN is not set.")
        else:
            dhan_broker = DhanBroker()
            dhan_broker.connect()
    except Exception as e:
        print(f"DhanHQ connection failed: {e}")

if __name__ == "__main__":
    test_broker_connections()