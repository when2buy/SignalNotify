import requests
from datetime import datetime
from main import notify

def get_btc_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    response = requests.get(url)
    return response.json()["bitcoin"]["usd"]

def send_btc_alert():
    price = get_btc_price()
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"BTC Price: ${price:,.2f}\nTime: {time}"
    notify("email", message)
    print(f"Sent: BTC ${price:,.2f}")

if __name__ == "__main__":
    send_btc_alert()
