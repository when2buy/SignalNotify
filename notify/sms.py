import requests
import config

def send(message):
    """Send SMS via Twilio"""
    url = f"https://api.twilio.com/2010-04-01/Accounts/{config.TWILIO_ACCOUNT_SID}/Messages.json"
    data = {
        "From": config.TWILIO_FROM_NUMBER,
        "To": config.TWILIO_TO_NUMBER,
        "Body": message
    }
    response = requests.post(url, data=data, auth=(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN))
    return response.ok
