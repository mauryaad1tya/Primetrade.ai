from __future__ import annotations

import typer
from rich import print
from dotenv import load_dotenv

from .logger import setup_logger
from .market_orders import place_market_order
from .limit_orders import place_limit_order
from .advanced.stop_limit import place_stop_limit
from .advanced.oco import place_simulated_oco
from .advanced.twap import twap_order

load_dotenv()
app = typer.Typer(add_completion=False, help="Binance USDT-M Futures Order Bot")
logger = setup_logger()


@app.command()
def market(
    symbol: str = typer.Argument(..., help="e.g., BTCUSDT"),
    side: str = typer.Argument(..., help="BUY or SELL"),
    quantity: float = typer.Argument(..., help="Order quantity"),
    reduce_only: bool = typer.Option(False, help="Reduce-only flag"),
    dry_run: bool = typer.Option(False, help="Print only, do not place orders"),
):
    side = side.upper()
    res = place_market_order(symbol, side, quantity, reduce_only=reduce_only, dry_run=dry_run)
    print(res)


@app.command()
def limit(
    symbol: str,
    side: str,
    quantity: float,
    price: float = typer.Option(..., "--price", help="Limit price"),
    tif: str = typer.Option("GTC", help="Time in force: GTC/IOC/FOK"),
    reduce_only: bool = typer.Option(False, help="Reduce-only flag"),
    dry_run: bool = typer.Option(False, help="Print only, do not place orders"),
):
    side = side.upper()
    res = place_limit_order(symbol, side, quantity, price, tif=tif, reduce_only=reduce_only, dry_run=dry_run)
    print(res)


@app.command("stop-limit")
def stop_limit(
    symbol: str,
    side: str,
    quantity: float,
    stop_price: float = typer.Option(..., "--stop-price", help="Stop trigger price"),
    limit_price: float = typer.Option(..., "--limit-price", help="Limit price once triggered"),
    working_type: str = typer.Option("CONTRACT_PRICE", help="CONTRACT_PRICE or MARK_PRICE"),
    dry_run: bool = typer.Option(False, help="Print only, do not place orders"),
):
    side = side.upper()
    res = place_stop_limit(symbol, side, quantity, stop_price, limit_price, working_type=working_type, dry_run=dry_run)
    print(res)


@app.command()
def oco(
    symbol: str,
    side: str,
    quantity: float,
    take_profit: float = typer.Option(..., "--take-profit", help="Take profit price"),
    stop: float = typer.Option(..., "--stop", help="Stop price for stop-market"),
    dry_run: bool = typer.Option(False, help="Print only, do not place orders"),
):
    side = side.upper()
    res = place_simulated_oco(symbol, side, quantity, take_profit, stop, dry_run=dry_run)
    print(res)


@app.command()
def twap(
    symbol: str,
    side: str,
    total_qty: float = typer.Option(..., "--total-qty", help="Total quantity to buy/sell"),
    slices: int = typer.Option(5, help="Number of slices"),
    duration: float = typer.Option(60, help="Total duration in seconds"),
    jitter: float = typer.Option(0.2, help="Interval jitter proportion (0-1)"),
    dry_run: bool = typer.Option(False, help="Print only, do not place orders"),
):
    side = side.upper()
    res = twap_order(symbol, side, total_qty, slices, duration, jitter=jitter, dry_run=dry_run)
    print({"status": "ok", "details": str(res)})


if __name__ == "__main__":
    app()
