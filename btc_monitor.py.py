# btc_monitor.py
import time
from datetime import datetime
from config import LOW_THRESHOLD, HIGH_THRESHOLD, BIG_MOVE, VOLATILE_THRESHOLD, CHECK_INTERVAL
from telegram_bot import send_telegram
from binance_api import get_btc_price
from logger import log_price

last_price = None
alert_status = None
hourly_price = None
last_hour = None
last_alert_time = 0  # Cooldown tracker
COOLDOWN = 60  # seconds between repeated alerts

while True:
    try:
        price = get_btc_price()
        if price is None:
            time.sleep(CHECK_INTERVAL)
            continue

        timestamp = datetime.now()
        current_hour = timestamp.hour
        send_alert = False
        message = ""
        alert_type = "NORMAL"

        # Calculate change
        change = 0 if last_price is None else price - last_price
        change_percent = 0 if last_price is None else (change / last_price) * 100

        print(f"💰 BTC Price: {price} | Change: {change:.2f} ({change_percent:.2f}%)")

        # --- Threshold crossing alerts ---
        if last_price is not None:
            # Crossed HIGH threshold
            if last_price <= HIGH_THRESHOLD < price:
                message = f"🔴 *BTC HIGH:* `{price}` ⬆️ | Change: *{change:.2f}*"
                alert_type = "HIGH"
                send_alert = True
                alert_status = "HIGH"

            # Crossed LOW threshold
            elif last_price >= LOW_THRESHOLD > price:
                message = f"🟡 *BTC LOW:* `{price}` ⬇️ | Change: *{change:.2f}*"
                alert_type = "LOW"
                send_alert = True
                alert_status = "LOW"

            # Back to normal range
            elif LOW_THRESHOLD <= price <= HIGH_THRESHOLD and alert_status is not None:
                message = f"🟢 *BTC NORMAL:* `{price}` | Change: *{change:.2f}*"
                alert_type = "NORMAL"
                send_alert = True
                alert_status = None
        else:
            # First run, force HIGH or LOW alert if outside thresholds
            if price > HIGH_THRESHOLD:
                message = f"🔴 *BTC HIGH:* `{price}` ⬆️ | Change: *{change:.2f}*"
                alert_type = "HIGH"
                send_alert = True
                alert_status = "HIGH"
            elif price < LOW_THRESHOLD:
                message = f"🟡 *BTC LOW:* `{price}` ⬇️ | Change: *{change:.2f}*"
                alert_type = "LOW"
                send_alert = True
                alert_status = "LOW"

        # --- Big move alert ---
        if last_price is not None and abs(change) > BIG_MOVE:
            if message:  # append to existing message
                message += f" ⚡ *BIG MOVE!*"
            else:
                message = f"⚡ *BTC BIG MOVE!* `{price}` | Change: *{change:.2f}*"
            send_alert = True

        # Send Telegram message if cooldown passed
        if send_alert and time.time() - last_alert_time > COOLDOWN:
            send_telegram(message)
            last_alert_time = time.time()

        # --- Logging ---
        log_price(timestamp.strftime("%Y-%m-%d %H:%M:%S"), price, change, alert_type)

        # --- Hourly volatility check ---
        if current_hour != last_hour:
            if hourly_price is not None:
                hourly_change = abs(price - hourly_price)
                if hourly_change > VOLATILE_THRESHOLD:
                    send_telegram(f"🌪️ *MARKET VOLATILE!* Hourly change: `{hourly_change:.2f}` USD")
                else:
                    send_telegram(f"✅ *Market Stable:* Hourly change: `{hourly_change:.2f}` USD")
            hourly_price = price
            last_hour = current_hour

        last_price = price
        time.sleep(CHECK_INTERVAL)

    except Exception as e:
        print("❌ Error:", e)
        time.sleep(5)