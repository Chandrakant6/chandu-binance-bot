# src/advanced/oco.py
import argparse, time
from client import get_futures_client
from validators import validate_symbol, validate_quantity, validate_price
from logger import get_logger

logger = get_logger("oco")

def place_oco(symbol, side, quantity, take_profit_price, stop_loss_price, poll_interval=3, timeout=600):
    """
    Naive OCO:
      - Place TP as LIMIT on opposite side of entry direction (if you want to close)
      - Place SL as STOP_MARKET
      - Poll for fills; when one filled, cancel the other.
    This assumes there is an existing position or that orders are intended to close it.
    For simplicity, this function places two close orders (you may want to adapt to open positions).
    """
    client = get_futures_client()
    logger.info("Placing OCO for %s qty=%s TP=%s SL=%s", symbol, quantity, take_profit_price, stop_loss_price)

    # For futures, closing side is opposite of entry. We'll assume user passes correct side semantics.
    try:
        # Place TP limit (reduce-only flag might be needed depending on position; python-binance supports 'reduceOnly')
        tp_order = client.futures_create_order(
            symbol=symbol,
            side='SELL' if True else 'BUY',  # placeholder if you want to close long -> SELL
            type='LIMIT',
            timeInForce='GTC',
            quantity=quantity,
            price=str(take_profit_price)
        )
        logger.info("TP order placed: %s", tp_order)
    except Exception as e:
        logger.exception("TP order placement failed: %s", e)
        raise

    try:
        sl_order = client.futures_create_order(
            symbol=symbol,
            side='SELL' if True else 'BUY',  # placeholder; in practice determine from position side
            type='STOP_MARKET',
            stopPrice=str(stop_loss_price),
            closePosition=False,
            quantity=quantity
        )
        logger.info("SL order placed: %s", sl_order)
    except Exception as e:
        logger.exception("SL order placement failed: %s", e)
        # try cancel TP
        try:
            client.futures_cancel_order(symbol=symbol, orderId=tp_order['orderId'])
        except Exception:
            pass
        raise

    tp_id = tp_order['orderId']
    sl_id = sl_order['orderId']

    elapsed = 0
    while elapsed < timeout:
        try:
            # check TP
            tp_status = client.futures_get_order(symbol=symbol, orderId=tp_id)
            sl_status = client.futures_get_order(symbol=symbol, orderId=sl_id)
            logger.info("TP status: %s; SL status: %s", tp_status.get('status'), sl_status.get('status'))
            if tp_status.get('status') == 'FILLED':
                logger.info("TP filled; cancelling SL")
                client.futures_cancel_order(symbol=symbol, orderId=sl_id)
                return {"winner": "TP", "tp": tp_status, "sl": sl_status}
            if sl_status.get('status') == 'FILLED':
                logger.info("SL filled; cancelling TP")
                client.futures_cancel_order(symbol=symbol, orderId=tp_id)
                return {"winner": "SL", "tp": tp_status, "sl": sl_status}
        except Exception as e:
            logger.exception("Error polling OCO orders: %s", e)
        time.sleep(poll_interval)
        elapsed += poll_interval

    # timeout: cancel both
    try:
        client.futures_cancel_order(symbol=symbol, orderId=tp_id)
        client.futures_cancel_order(symbol=symbol, orderId=sl_id)
    except Exception:
        pass
    raise TimeoutError("OCO timeout: neither TP nor SL filled within timeout")

def main():
    p = argparse.ArgumentParser(description="Naive OCO for futures")
    p.add_argument("symbol")
    p.add_argument("quantity")
    p.add_argument("take_profit")
    p.add_argument("stop_loss")
    args = p.parse_args()

    symbol = validate_symbol(args.symbol)
    qty = validate_quantity(args.quantity)
    tp = validate_price(args.take_profit)
    sl = validate_price(args.stop_loss)

    res = place_oco(symbol, qty, tp, sl)
    print("OCO result:", res)

if __name__ == "__main__":
    main()
