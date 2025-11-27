# src/limit_orders.py
import argparse
from client import get_futures_client
from validators import validate_symbol, validate_side, validate_quantity, validate_price
from logger import get_logger

logger = get_logger("limit_orders")

def place_limit(symbol, side, quantity, price, time_in_force='GTC'):
    client = get_futures_client()
    logger.info("Placing limit order: %s %s %s @ %s", symbol, side, quantity, price)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            timeInForce=time_in_force,
            quantity=quantity,
            price=str(price)
        )
        logger.info("Order response: %s", resp)
        return resp
    except Exception as e:
        logger.exception("Limit order failed: %s", e)
        raise

def main():
    p = argparse.ArgumentParser(description="Place a Binance Futures limit order")
    p.add_argument("symbol")
    p.add_argument("side")
    p.add_argument("quantity")
    p.add_argument("price")
    args = p.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    qty = validate_quantity(args.quantity)
    price = validate_price(args.price)

    resp = place_limit(symbol, side, qty, price)
    print("Order placed:", resp)

if __name__ == "__main__":
    main()
