import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fyers_apiv3 import fyersModel
from src.config import config

def generate_fyers_token():
    """
    A utility script to generate a Fyers API access token.
    """
    session = fyersModel.SessionModel(
        client_id=config.FYERS_APP_ID,
        secret_key=config.FYERS_SECRET_KEY,
        redirect_uri=config.FYERS_REDIRECT_URL,
        response_type="code",
        grant_type="authorization_code"
    )

    # Generate the auth link
    response = session.generate_authcode()
    print("Please open the following link in your browser to authorize the application:")
    print(response)
    print("-" * 80)

    # Get the auth code from the user
    auth_code = input("After authorizing, you will be redirected to a URL. Please paste the 'auth_code' from that URL here: ")

    try:
        session.set_token(auth_code)
        access_token = session.generate_token()
        print("-" * 80)
        print("Successfully generated access token!")
        print(f"Your Fyers Access Token is: {access_token}")
        print("-" * 80)
        print("Please set this token as the `FYERS_ACCESS_TOKEN` environment variable.")
    except Exception as e:
        print(f"Error generating access token: {e}")

if __name__ == "__main__":
    generate_fyers_token()