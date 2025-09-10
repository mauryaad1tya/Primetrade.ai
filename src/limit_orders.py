from __future__ import annotations

from .exchange import get_client
from .validators import validate_symbol, validate_quantity, validate_price, Side
from .logger import setup_logger

logger = setup_logger()


def place_limit_order(symbol: str, side: Side, quantity: float, price: float, tif: str = "GTC", reduce_only: bool | None = None, dry_run: bool = False):
    symbol = validate_symbol(symbol)
    qty = validate_quantity(symbol, quantity)
    price = validate_price(symbol, price)

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "timeInForce": tif,
        "quantity": qty,
        "price": price,
    }
    if reduce_only is not None:
        params["reduceOnly"] = reduce_only

    if dry_run:
        logger.info(f"[DRY-RUN] LIMIT {side} {qty} {symbol} @ {price} {tif}")
        return {"dry_run": True, **params}

    logger.info(f"Placing LIMIT order: {params}")
    res = get_client().new_order(**params)
    logger.info(f"Order response: {res}")
    return res
