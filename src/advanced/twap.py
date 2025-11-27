# src/advanced/twap.py
import argparse, time
from client import get_futures_client
from validators import validate_symbol, validate_quantity
from logger import get_logger

logger = get_logger("twap")

def twap_market_buy(symbol, total_qty, chunks=5, interval=10):
    """
    Split total_qty into `chunks` equal parts and place market orders every `interval` seconds.
    """
    client = get_futures_client()
    chunk_qty = total_qty / chunks
    results = []
    for i in range(chunks):
        logger.info("TWAP chunk %d/%d placing market order qty=%s", i+1, chunks, chunk_qty)
        try:
            resp = client.futures_create_order(
                symbol=symbol,
                side='BUY',
                type='MARKET',
                quantity=chunk_qty
            )
            results.append(resp)
            logger.info("TWAP chunk response: %s", resp)
        except Exception as e:
            logger.exception("TWAP chunk failed: %s", e)
            results.append({"error": str(e)})
        if i < chunks - 1:
            time.sleep(interval)
    return results

def main():
    p = argparse.ArgumentParser(description="Simple TWAP (market) executor")
    p.add_argument("symbol")
    p.add_argument("total_qty")
    p.add_argument("--chunks", type=int, default=5)
    p.add_argument("--interval", type=int, default=10)
    args = p.parse_args()

    symbol = validate_symbol(args.symbol)
    total = validate_quantity(args.total_qty)
    res = twap_market_buy(symbol, total, chunks=args.chunks, interval=args.interval)
    print("TWAP results:", res)

if __name__ == "__main__":
    main()
