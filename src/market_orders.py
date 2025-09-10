from __future__ import annotations

from typing import Optional
from binance.error import ClientError, ServerError
from .exchange import get_client
from .validators import validate_symbol, validate_quantity, Side
from .logger import setup_logger
from .config import get_settings

logger = setup_logger()


def place_market_order(symbol: str, side: Side, quantity: float, reduce_only: bool | None = None, dry_run: bool = False):
    symbol = validate_symbol(symbol)
    qty = validate_quantity(symbol, quantity)

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": qty,
    }
    if reduce_only is not None:
        params["reduceOnly"] = reduce_only

    if dry_run:
        logger.info(f"[DRY-RUN] MARKET {side} {qty} {symbol}")
        return {"dry_run": True, **params}

    logger.info(f"Placing MARKET order: {params}")
    s = get_settings()
    try:
        res = get_client().new_order(recvWindow=s.recv_window, **params)
        logger.info(f"Order response: {res}")
        return res
    except ClientError as e:
        logger.error(f"ClientError placing MARKET: status={e.status_code} code={e.error_code} msg={e.error_message}")
        raise
    except ServerError as e:
        logger.error(f"ServerError placing MARKET: {e}")
        raise
