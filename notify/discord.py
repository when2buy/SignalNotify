import requests
import config

def send(message):
    """Send message via Discord Webhook"""
    response = requests.post(config.DISCORD_WEBHOOK_URL, json={"content": message})
    return response.ok
