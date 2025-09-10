from __future__ import annotations

from ..exchange import get_client
from ..validators import validate_symbol, validate_quantity, validate_price, Side
from ..logger import setup_logger

logger = setup_logger()


def place_stop_limit(symbol: str, side: Side, quantity: float, stop_price: float, limit_price: float, tif: str = "GTC", working_type: str = "CONTRACT_PRICE", dry_run: bool = False):
    symbol = validate_symbol(symbol)
    qty = validate_quantity(symbol, quantity)
    stop_price = validate_price(symbol, stop_price)
    limit_price = validate_price(symbol, limit_price)

    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP",
        "timeInForce": tif,
        "quantity": qty,
        "price": limit_price,
        "stopPrice": stop_price,
        "workingType": working_type,
    }

    if dry_run:
        logger.info(f"[DRY-RUN] STOP-LIMIT {side} {qty} {symbol} stop {stop_price} -> limit {limit_price}")
        return {"dry_run": True, **params}

    logger.info(f"Placing STOP-LIMIT: {params}")
    res = get_client().new_order(**params)
    logger.info(f"Order response: {res}")
    return res
