# src/client.py
import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

USE_TESTNET = os.getenv("USE_TESTNET", "False").lower() in ("1", "true", "yes")

FUTURES_URL = os.getenv("FUTURES_URL", "https://fapi.binance.com/fapi")
API_URL = os.getenv("API_URL", "https://api.binance.com")


def get_futures_client():
    if not API_KEY or not API_SECRET:
        raise EnvironmentError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")
    client = Client(API_KEY, API_SECRET)
    if USE_TESTNET:
        # python-binance uses a special testnet REST base:
        client.FUTURES_URL = FUTURES_URL
        client.API_URL = API_URL
    return client
