# src/validators.py
def validate_symbol(symbol: str):
    if not isinstance(symbol, str) or len(symbol) < 4:
        raise ValueError("Invalid symbol format")
    return symbol.upper()

def validate_side(side: str):
    s = side.upper()
    if s not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    return s

def validate_quantity(qty: str):
    try:
        q = float(qty)
    except Exception:
        raise ValueError("quantity must be numeric")
    if q <= 0:
        raise ValueError("quantity must be > 0")
    return q

def validate_price(price: str):
    try:
        p = float(price)
    except Exception:
        raise ValueError("price must be numeric")
    if p <= 0:
        raise ValueError("price must be > 0")
    return p
