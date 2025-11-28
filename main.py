from notify import email, telegram, discord, sms

CHANNELS = {
    "email": email.send,
    "telegram": telegram.send,
    "discord": discord.send,
    "sms": sms.send,
}

def notify(channel, message):
    """Send notification via specified channel"""
    if channel not in CHANNELS:
        raise ValueError(f"Unknown channel: {channel}. Use: {list(CHANNELS.keys())}")
    return CHANNELS[channel](message)

def notify_all(message):
    """Send notification to all channels"""
    results = {}
    for channel, sender in CHANNELS.items():
        try:
            results[channel] = sender(message)
        except Exception as e:
            results[channel] = str(e)
    return results

if __name__ == "__main__":
    # Test examples
    print("Testing SignalNotify...")
    # notify("telegram", "AAPL +5% - Stock Alert!")
    # notify("discord", "TSLA breaking $200!")
    # notify("email", "Portfolio update: +2.5% today")
    # notify("sms", "Urgent: Stop loss triggered")
    print("Uncomment the lines above to test each channel")
