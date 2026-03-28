# Trading Bot

## Overview
This is a simple Python trading bot for Binance Futures Testnet.

## Features
- Market and Limit orders
- Buy and Sell support
- CLI input
- Logging and error handling

## How to Run

Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000

## Note
Testnet access may require VPN.
