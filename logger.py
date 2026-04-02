# logger.py
import csv
from config import CSV_FILE

def log_price(timestamp, price, change, alert):
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, price, change, alert])

# Create CSV header if file doesn't exist
try:
    with open(CSV_FILE, "x", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Price", "Change", "Alert"])
except FileExistsError:
    pass