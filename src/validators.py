from __future__ import annotations

from typing import Literal
from .exchange import get_symbol_info, round_qty, round_price

Side = Literal["BUY", "SELL"]


def validate_symbol(symbol: str) -> str:
    s = get_symbol_info(symbol.upper())
    if s.get("status") != "TRADING":
        raise ValueError(f"Symbol {symbol} not tradable: status={s.get('status')}")
    return s["symbol"]


def validate_quantity(symbol: str, quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be > 0")
    return round_qty(symbol, quantity)


def validate_price(symbol: str, price: float) -> float:
    if price <= 0:
        raise ValueError("Price must be > 0")
    return round_price(symbol, price)
