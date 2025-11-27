gi# Chandu Binance Bot

A Python-based Binance Futures trading bot that supports market, limit, and stop-limit orders for automated cryptocurrency trading. Built for simplicity, modularity, and easy customization.

## Features
- Place `BUY/SELL` orders on Binance Futures.
- Supports Market, Limit, and Stop-Limit orders.
- Modular Python code for easy extension.
- Works with Python 3.10+.
- Command-line interface for quick execution.
- Logging of order execution and errors.

## Installation

### 1. Clone the repository:
~~~shell
git clone https://github.com/Chandrakant6/chandu-binance-bot.git
cd chandu-binance-bot
~~~

### 2. Create and activate a virtual environment (recommended):
~~~shell 
python3 -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
~~~

### 3. Install dependencies:
~~~shell
pip install -r requirements.txt
~~~

### 4. Add your Binance API keys in `.env`:
~~~shell 
BINANCE_API_KEY = "your_binance_api_key_here"
BINANCE_API_SECRET = "your_binance_api_secret_here"
~~~

## Usage :-

### Run a command from the terminal:
~~~shell 
python3 -m src.advanced.stop_limit.py <SYMBOL> <SIDE> <QUANTITY> <STOP_PRICE> <LIMIT_PRICE>
~~~
### please avoid
~~~
python3 src/advanced/stop_limit.py ... 
~~~
as it throws `import error` 

### Example:
~~~shell 
python3 -m src.advanced.stop_limit.py BTCUSDT BUY 0.001 48_000 47_900
~~~

Parameters:

`SYMBOL` — Trading pair (e.g., BTCUSDT)  
`SIDE` — BUY or SELL  
`QUANTITY` — Amount to trade  
`STOP_PRICE` — Trigger price for stop-limit  
`LIMIT_PRICE` — Order execution price

## Project Structure
~~~shell 
chandu-binance-bot/
├─ src/
│  ├─ advanced/  
|  |  |- oco.py             # perform oco
|  |  |- stop_limit.py      # perform stop limit
|  |  |- twap.py            # perform twap
|  |
│  |─ client.py         # Binance API client setup
│  |- limit_order.py    # perform limit orders
|  |- logger.py         # logs events to bot.log
|  |- market_order.py   # perform market orders
|  |- validators.py     # validate inputs
|
|- .env                 # store your API_KEYS here
|- bot.log              # see loogs here
├─ requirements.txt     # see all dependencies here
└─ README.md            # 
~~~

## Notes

- Test thoroughly with testnet before trading real funds.
- Use risk management — trading cryptocurrencies involves high risk.
- Designed for educational and experimental purposes.
