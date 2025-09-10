from __future__ import annotations

import time
from typing import Tuple
from ..exchange import get_client
from ..validators import validate_symbol, validate_quantity, validate_price, Side
from ..logger import setup_logger

logger = setup_logger()


def place_simulated_oco(symbol: str, side: Side, quantity: float, take_profit: float, stop: float, poll_sec: float = 1.5, dry_run: bool = False) -> Tuple[dict, dict]:
    symbol = validate_symbol(symbol)
    qty = validate_quantity(symbol, quantity)
    tp = validate_price(symbol, take_profit)
    sl = validate_price(symbol, stop)

    client = get_client()

    tp_params = {
        "symbol": symbol,
        "side": side,
        "type": "TAKE_PROFIT",
        "timeInForce": "GTC",
        "quantity": qty,
        "price": tp,
        "stopPrice": tp,
        "reduceOnly": True,
    }
    sl_params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP_MARKET",
        "stopPrice": sl,
        "closePosition": False,
        "reduceOnly": True,
        "quantity": qty,
    }

    if dry_run:
        logger.info(f"[DRY-RUN] OCO TP {tp_params} | SL {sl_params}")
        return tp_params, sl_params

    logger.info(f"Placing OCO legs: TP={tp_params}, SL={sl_params}")
    tp_res = client.new_order(**tp_params)
    sl_res = client.new_order(**sl_params)

    tp_order_id = tp_res.get("orderId")
    sl_order_id = sl_res.get("orderId")

    while True:
        tp_o = client.get_order(symbol=symbol, orderId=tp_order_id)
        sl_o = client.get_order(symbol=symbol, orderId=sl_order_id)
        tp_status = tp_o.get("status")
        sl_status = sl_o.get("status")
        logger.debug(f"OCO poll: TP={tp_status} SL={sl_status}")
        if tp_status == "FILLED" and sl_status not in ("CANCELED", "FILLED"):
            logger.info("TP filled, canceling SL")
            client.cancel_order(symbol=symbol, orderId=sl_order_id)
            break
        if sl_status == "FILLED" and tp_status not in ("CANCELED", "FILLED"):
            logger.info("SL filled, canceling TP")
            client.cancel_order(symbol=symbol, orderId=tp_order_id)
            break
        if tp_status in ("CANCELED", "EXPIRED") and sl_status in ("CANCELED", "EXPIRED"):
            logger.info("Both orders not active; stopping monitor")
            break
        time.sleep(poll_sec)

    return tp_res, sl_res
