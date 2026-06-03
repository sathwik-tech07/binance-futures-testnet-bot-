import argparse

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        client = BinanceFuturesClient().get_client()
        manager = OrderManager(client)

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")

        if order_type == "MARKET":
            response = manager.place_market_order(
                args.symbol,
                side,
                quantity
            )

        else:
            if not args.price:
                raise ValueError(
                    "Price is required for LIMIT orders"
                )

            response = manager.place_limit_order(
                args.symbol,
                side,
                quantity,
                args.price
            )

        print("\n===== ORDER RESPONSE =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")

        print("\nOrder placed successfully!")

    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()