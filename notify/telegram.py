import requests
import config

def send(message):
    """Send message via Telegram Bot"""
    url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": config.TELEGRAM_CHAT_ID, "text": message}
    response = requests.post(url, data=data)
    return response.ok
