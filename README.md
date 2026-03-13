# Simplified Trading Bot (Binance Futures Testnet)

## Overview
This project is a Python CLI trading bot that places MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M).

It supports:
- BUY and SELL orders
- MARKET and LIMIT order types
- CLI input validation
- Logging of API requests and responses
- Error handling

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── logs/

## Setup

1. Clone the repository

2. Create a virtual environment

3. Install dependencies

4. Add API keys in `.env`

## Running the Bot

### MARKET Order

### LIMIT Order

## Logging

All API requests and responses are logged to: