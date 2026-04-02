# binance_api.py
import requests
from config import BINANCE_URL

def get_btc_price():
    try:
        response = requests.get(BINANCE_URL)
        data = response.json()
        return float(data["price"])
    except Exception as e:
        print("❌ Error fetching BTC price:", e)
        return None