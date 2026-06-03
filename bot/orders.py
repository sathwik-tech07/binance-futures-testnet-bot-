from binance.exceptions import BinanceAPIException


class OrderManager:
    def __init__(self, client):
        self.client = client

    def place_market_order(self, symbol, side, quantity):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            return response

        except BinanceAPIException as e:
            raise Exception(f"Binance API Error: {e}")

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            return response

        except BinanceAPIException as e:
            raise Exception(f"Binance API Error: {e}")