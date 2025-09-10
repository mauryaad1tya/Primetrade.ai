from __future__ import annotations

from typing import Any, Dict
from functools import lru_cache
from tenacity import retry, stop_after_attempt, wait_fixed

from binance.um_futures import UMFutures

from .config import get_settings

TESTNET_URL = "https://testnet.binancefuture.com"
MAINNET_URL = "https://fapi.binance.com"

@lru_cache
def get_client() -> UMFutures:
    s = get_settings()
    base_url = TESTNET_URL if s.testnet else MAINNET_URL
    return UMFutures(key=s.api_key, secret=s.api_secret, base_url=base_url)

@retry(stop=stop_after_attempt(3), wait=wait_fixed(1))
def get_exchange_info() -> Dict[str, Any]:
    return get_client().exchange_info()

@lru_cache
def get_symbol_info(symbol: str) -> Dict[str, Any]:
    info = get_exchange_info()
    for s in info.get("symbols", []):
        if s.get("symbol") == symbol.upper():
            return s
    raise ValueError(f"Symbol not found in exchangeInfo: {symbol}")


def _get_filter(symbol_info: Dict[str, Any], ftype: str) -> Dict[str, Any]:
    for f in symbol_info.get("filters", []):
        if f.get("filterType") == ftype:
            return f
    raise ValueError(f"Filter {ftype} not found for {symbol_info.get('symbol')}")


def round_qty(symbol: str, quantity: float) -> float:
    import math

    s = get_symbol_info(symbol)
    lot = _get_filter(s, "LOT_SIZE")
    step = float(lot["stepSize"]) 
    min_qty = float(lot.get("minQty", step))
    if step <= 0:
        return quantity
    steps = math.floor(quantity / step)
    qty = max(steps * step, min_qty)
    return float(f"{qty:.10f}")


def round_price(symbol: str, price: float) -> float:
    import math

    s = get_symbol_info(symbol)
    pf = _get_filter(s, "PRICE_FILTER")
    tick = float(pf["tickSize"]) 
    if tick <= 0:
        return price
    ticks = math.floor(price / tick)
    pr = ticks * tick
    return float(f"{pr:.10f}")
