import requests, time, math, os

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = "-1003161619696"  # tera channel ID
STEP = 100  # har 100$ move par message
SLEEP = 20  # har 20 second me check

def get_btc_price():
    try:
        r = requests.get("https://api.coindesk.com/v1/bpi/currentprice/USD.json").json()
        return float(r["bpi"]["USD"]["rate"].replace(",", ""))
    except:
        return None

def send_msg(text):
    requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                 params={"chat_id": CHAT_ID, "text": text})

last_level = None
for _ in range(5):
    price = get_btc_price()
    if price:
        level = math.floor(price / STEP) * STEP
        if level != last_level:
            send_msg(f"BTC - CMP : {int(price)}$")
            last_level = level
    time.sleep(SLEEP)
