# src/market_orders.py
import argparse
from client import get_futures_client
from validators import validate_symbol, validate_side, validate_quantity
from logger import get_logger

logger = get_logger("market_orders")

def place_market(symbol, side, quantity):
    client = get_futures_client()
    logger.info("Placing market order: %s %s %s", symbol, side, quantity)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        logger.info("Order response: %s", resp)
        return resp
    except Exception as e:
        logger.exception("Market order failed: %s", e)
        raise

def main():
    p = argparse.ArgumentParser(description="Place a Binance Futures market order")
    p.add_argument("symbol")
    p.add_argument("side")
    p.add_argument("quantity")
    args = p.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    qty = validate_quantity(args.quantity)

    resp = place_market(symbol, side, qty)
    print("Order placed:", resp)

if __name__ == "__main__":
    main()
