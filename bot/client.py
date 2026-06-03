from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(
            self.api_key,
            self.api_secret,
            testnet=True
        )

    def get_client(self):
        return self.client