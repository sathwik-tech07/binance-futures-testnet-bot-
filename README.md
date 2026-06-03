# Binance Futures Testnet Trading Bot

## Overview

This project is a Python-based command-line trading bot that interacts with the Binance Futures Testnet API. It allows users to place BUY and SELL orders through terminal commands.

## Features

* Binance Futures Testnet integration
* Command-line interface (CLI)
* Environment variable configuration using `.env`
* Input validation
* Order execution and response display
* Logging support

## Project Structure

```text
trading-bot/
│
├── cli.py
├── README.md
├── requirements.txt
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
└── .env
```

## Installation

1. Create a virtual environment:

```bash
python -m venv venv
```

2. Activate the virtual environment:

```bash
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
```

## Usage

### Buy Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Sell Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

## Sample Output

```text
===== ORDER RESPONSE =====
Order ID: 14064564520
Status: NEW
Executed Qty: 0.0000

Order placed successfully!
