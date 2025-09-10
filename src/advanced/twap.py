from __future__ import annotations

import time
import random
from ..validators import validate_symbol, validate_quantity, Side
from ..market_orders import place_market_order
from ..logger import setup_logger

logger = setup_logger()


def twap_order(symbol: str, side: Side, total_qty: float, slices: int, duration: float, jitter: float = 0.2, dry_run: bool = False):
    symbol = validate_symbol(symbol)
    if slices <= 0:
        raise ValueError("slices must be > 0")
    if duration <= 0:
        raise ValueError("duration must be > 0")

    qty_per = total_qty / slices
    qty_per = validate_quantity(symbol, qty_per)
    interval = duration / slices

    logger.info(f"Starting TWAP: {slices} slices, qty/slice={qty_per}, interval~{interval:.2f}s")
    for i in range(slices):
        wait = interval
        if jitter > 0:
            jitter_amt = interval * jitter
            wait = max(0, random.uniform(interval - jitter_amt, interval + jitter_amt))

        logger.info(f"TWAP slice {i+1}/{slices}, waiting {wait:.2f}s")
        if i > 0:
            time.sleep(wait)
        place_market_order(symbol, side, qty_per, dry_run=dry_run)

    logger.info("TWAP completed")
