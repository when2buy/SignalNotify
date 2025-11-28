# SignalNotify

A super simple, open-source notification system for stock/crypto alerts. Get alerts via Email, Telegram, Discord, or SMS.

**Features:**
- Multi-channel notifications
- Bitcoin price alerts with ChatGPT analysis
- Unified interface: `notify(channel, message)`
- < 100 lines of core code

## Channel Support

| Channel | Status | Description |
|---------|--------|-------------|
| Email | ✅ Ready | Gmail SMTP |
| Telegram | 🚧 TODO | Bot API implemented, needs testing |
| Discord | 🚧 TODO | Webhook implemented, needs testing |
| SMS | 🚧 TODO | Twilio API implemented, needs testing |
| OpenAI | ✅ Ready | ChatGPT analysis for BTC |

## Quick Start

```bash
# 1. Clone
git clone https://github.com/when2buy/SignalNotify.git
cd SignalNotify

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure
cp .env.example .env
# Edit .env with your credentials

# 4. Run
python bitcoin_alert.py          # Simple BTC price alert
python bitcoin_analysis.py       # BTC analysis with ChatGPT
```

## Configuration

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

### Email (Gmail) ✅
1. Enable 2FA on your Google account
2. Generate App Password: Google Account -> Security -> App Passwords
3. Add to `.env`:
   ```
   EMAIL_ADDRESS=your-email@gmail.com
   EMAIL_PASSWORD=your-app-password
   EMAIL_RECIPIENT=recipient@example.com
   ```

### OpenAI (for ChatGPT analysis) ✅
1. Get API key from [platform.openai.com](https://platform.openai.com)
2. Add to `.env`:
   ```
   OPENAI_API_KEY=sk-your-api-key
   ```

### Telegram 🚧
1. Create a bot via [@BotFather](https://t.me/botfather) -> get `BOT_TOKEN`
2. Send a message to your bot, then visit `https://api.telegram.org/bot<TOKEN>/getUpdates` -> get `CHAT_ID`
3. Add to `.env`

### Discord 🚧
1. Server Settings -> Integrations -> Webhooks -> New Webhook
2. Copy Webhook URL -> add to `.env`

### SMS (Twilio) 🚧
1. Sign up at [twilio.com](https://twilio.com)
2. Get Account SID, Auth Token, and a phone number
3. Add to `.env`

## Usage

### Basic Notifications

```python
from main import notify, notify_all

# Single channel
notify("telegram", "AAPL +5%!")
notify("discord", "TSLA breaking $200!")
notify("email", "Portfolio update")
notify("sms", "Stop loss triggered")

# All channels at once
notify_all("Market crash alert!")
```

### Bitcoin Alerts

```bash
# Simple price alert
python bitcoin_alert.py

# Full analysis with ChatGPT
python bitcoin_analysis.py
```

## File Structure

```
SignalNotify/
├── notify/
│   ├── email.py          # Gmail SMTP
│   ├── telegram.py       # Telegram Bot
│   ├── discord.py        # Discord Webhook
│   └── sms.py            # Twilio SMS
├── main.py               # Unified notify() interface
├── config.py             # Load env variables
├── bitcoin_alert.py      # Simple BTC price alert
├── bitcoin_analysis.py   # BTC analysis with ChatGPT
├── .env.example          # Config template
└── requirements.txt
```

## License

MIT License - Use it however you want!
