import os

class Config:
    # Fyers API Credentials
    FYERS_APP_ID = os.environ.get("FYERS_APP_ID", "YOUR_APP_ID")
    FYERS_SECRET_KEY = os.environ.get("FYERS_SECRET_KEY", "YOUR_SECRET_KEY")
    FYERS_REDIRECT_URL = os.environ.get("FYERS_REDIRECT_URL", "YOUR_REDIRECT_URL")
    FYERS_ACCESS_TOKEN = os.environ.get("FYERS_ACCESS_TOKEN", "YOUR_ACCESS_TOKEN")

    # DhanHQ API Credentials
    DHAN_CLIENT_ID = os.environ.get("DHAN_CLIENT_ID", "YOUR_CLIENT_ID")
    DHAN_ACCESS_TOKEN = os.environ.get("DHAN_ACCESS_TOKEN", "YOUR_ACCESS_TOKEN")

    # Database
    MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/trading_system")

config = Config()