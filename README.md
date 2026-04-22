# Binance Futures Testnet Trading Bot

## Features

- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Logging of requests and errors
- Input validation

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Run the bot:

### MARKET order:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT order:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## Notes

- Binance Testnet API used
- Dummy API keys used for testing
- Orders are simulated if API fails

## Logs

Check bot.log for request and error logs
