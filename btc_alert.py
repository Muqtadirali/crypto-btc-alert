import requests
import os
import math
import time

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

COIN = "bitcoin"
INTERVAL = 100
SLEEP_TIME = 20

last_notified = None

while True:
    try:
        price = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={COIN}&vs_currencies=usd").json()[COIN]["usd"]
        rounded_price = round(price / INTERVAL) * INTERVAL

        if rounded_price != last_notified:
            text = f"BTC - CMP:- {price}"
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={"chat_id": CHAT_ID, "text": text})
            print(f"Sent: {text}")
            last_notified = rounded_price

        time.sleep(SLEEP_TIME)
    except Exception as e:
        print("Error:", e)
        time.sleep(20)
