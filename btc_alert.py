import requests, time, math, os

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = "-1003161619696"
STEP = 100
SLEEP = 60  # har 60 sec me check

def get_btc_price():
    try:
        r = requests.get("https://api.coindesk.com/v1/bpi/currentprice/USD.json").json()
        return float(r["bpi"]["USD"]["rate"].replace(",", ""))
    except:
        return None

def send_msg(text):
    try:
        requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                     params={"chat_id": CHAT_ID, "text": text})
    except:
        pass

last_level = None
for i in range(10):  # har run me 10 baar check karega
    price = get_btc_price()
    if price:
        level = math.floor(price / STEP) * STEP
        if level != last_level:
            send_msg(f"BTC - CMP : {int(price)}$")
            last_level = level
    time.sleep(SLEEP)
