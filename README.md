# Binance USDT‑M Futures Order Bot (CLI)

Hi! This is a small but complete CLI trading bot I built for an internship assignment. It focuses on clean structure, safe defaults (Testnet first), and easy reproducibility. You can place Market, Limit, Stop‑Limit, Simulated OCO, and TWAP orders with input validation and structured logs.

## Features
- Market and Limit orders (mandatory)
- Advanced: Stop-Limit, Simulated OCO (TP+SL), TWAP slicing
- Validation against exchange filters (min/max qty, step size, tick size)
- Testnet support by default for safe testing
- Structured logs to `bot.log`

## Project Structure
```
project_root/
├─ src/
│  ├─ cli.py
│  ├─ config.py
│  ├─ logger.py
│  ├─ exchange.py
│  ├─ validators.py
│  ├─ market_orders.py
│  ├─ limit_orders.py
│  └─ advanced/
│     ├─ stop_limit.py
│     ├─ oco.py
│     └─ twap.py
├─ .env.example
├─ requirements.txt
├─ README.md
├─ report.md  (export as report.pdf when submitting)
└─ .gitignore
```

## Setup (quick and friendly)
1. Create and activate a Python 3.10+ virtual env.
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Copy `.env.example` to `.env` and fill your API credentials. It defaults to `BINANCE_TESTNET=true` for safety.

## Usage
Run these from the project root. Examples use `BTCUSDT` perpetual.

- Market (positional args):
```
python -m src.cli market BTCUSDT BUY 0.001
```
- Limit (positional + price option):
```
python -m src.cli limit BTCUSDT SELL 0.001 --price 70000
```
- Stop-Limit (positional + options):
```
python -m src.cli stop-limit BTCUSDT SELL 0.001 --stop-price 68000 --limit-price 67980
```
- Simulated OCO (positional + options):
```
python -m src.cli oco BTCUSDT SELL 0.001 --take-profit 72000 --stop 68000
```
- TWAP (positional + options):
```
python -m src.cli twap BTCUSDT BUY --total-qty 0.01 --slices 10 --duration 300
```

Tip: add `--dry-run` to simulate actions without sending orders.

## Notes
- Uses `binance-futures-connector` (UMFutures) and `binance-connector`.
- OCO is simulated on Futures by placing both legs and canceling the other when one fills.
- Make sure your keys have Futures enabled. Test safely on https://testnet.binancefuture.com first.

## Logging
Actions, requests, and errors go to `bot.log` (JSON) and the console (colorized). Set `LOG_LEVEL=DEBUG` in `.env` to see more.

## Why this design?
- Clear modules per responsibility (`src/`), easy to navigate.
- Validation against exchange filters to avoid rejected orders.
- Simulated OCO keeps things simple without extra features.

## Report
`report.md` is a simple template for screenshots and notes. Export it as `report.pdf` if needed.
