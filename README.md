# BTC Live Monitor & Telegram Alert Bot
- Real-time BTC monitoring bot with Telegram alerts, big-move detection, and hourly volatility tracking     using Python & Binance API.

## Overview

Real-time Bitcoin (BTC) monitoring bot that sends Telegram alerts based on:
- Price thresholds
- Big price movements
- Hourly volatility

## Features

- Low/High alerts with emojis and Markdown
- Big moves detection (>20 USD)
- Hourly volatility scan (>100 USD)
- Logs all prices and alerts to CSV

## Project Structure

btc_monitor/
├── btc_monitor.py
├── config.py
├── telegram_bot.py
├── binance_api.py
├── logger.py
├── requirements.txt
└── README.md


## Installation
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Update `config.py` with your Telegram bot token and chat_id
4. Run `python btc_monitor.py`

## Future Improvements

- Reaction tracking (BUY / SELL / IGNORE)
- Interactive dashboard with charts
- Multiple cryptocurrency monitoring

## How to Use BTC Live Monitor Bot

# Prerequisites:
Python 3 installed
Telegram account, bot token, and chat ID
# Clone & Install:
git clone https://github.com/yourusername/btc_monitor.git
cd btc_monitor
pip install -r requirements.txt
# Configure Bot:
Open config.py and set:
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"
LOW_THRESHOLD = 66000
HIGH_THRESHOLD = 66500
BIG_MOVE = 20
VOLATILE_THRESHOLD = 100
CHECK_INTERVAL = 5

#### Run the bot 
--- to start run btc_monitor.py

✅ Alerts Example:

🟡 BTC LOW, 🔴 BTC HIGH, ⚡ BIG MOVE, 🌪️ Market Volatile, ✅ Market Stable
