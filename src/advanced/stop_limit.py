# src/advanced/stop_limit.py
import argparse, time
from client import get_futures_client
from validators import validate_symbol, validate_side, validate_quantity, validate_price
from logger import get_logger

logger = get_logger("stop_limit")

def place_stop_limit(symbol, side, quantity, stop_price, limit_price, poll_interval=2, timeout=300):
    """
    Naive implementation: place a STOP_MARKET or STOP order when stop_price reached.
    We'll poll the latest mark price and place a LIMIT when trigger condition satisfied.
    """
    client = get_futures_client()
    logger.info("Starting stop-limit: %s %s %s stop=%s limit=%s", symbol, side, quantity, stop_price, limit_price)

    elapsed = 0
    while elapsed < timeout:
        try:
            ticker = client.futures_mark_price(symbol=symbol)
            mark = float(ticker.get("markPrice") or ticker.get("price") or 0)
            logger.info("Mark price: %s", mark)
            if (side == "BUY" and mark >= stop_price) or (side == "SELL" and mark <= stop_price):
                # trigger -> place limit
                resp = client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='LIMIT',
                    timeInForce='GTC',
                    quantity=quantity,
                    price=str(limit_price)
                )
                logger.info("Stop triggered. Limit placed: %s", resp)
                return resp
        except Exception as e:
            logger.exception("Error while polling mark price: %s", e)
        time.sleep(poll_interval)
        elapsed += poll_interval

    raise TimeoutError("Stop price not reached within timeout")

def main():
    p = argparse.ArgumentParser(description="Stop-limit (poll-trigger) for futures")
    p.add_argument("symbol")
    p.add_argument("side")
    p.add_argument("quantity")
    p.add_argument("stop_price")
    p.add_argument("limit_price")
    args = p.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    qty = validate_quantity(args.quantity)
    stop = validate_price(args.stop_price)
    limit = validate_price(args.limit_price)

    resp = place_stop_limit(symbol, side, qty, stop, limit)
    print("Stop-limit result:", resp)

if __name__ == "__main__":
    main()
