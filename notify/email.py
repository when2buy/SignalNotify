import smtplib
from email.mime.text import MIMEText
import config

def send(message, subject="Stock Alert"):
    """Send email via Gmail SMTP"""
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = config.EMAIL_ADDRESS
    msg["To"] = config.EMAIL_RECIPIENT

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        server.sendmail(config.EMAIL_ADDRESS, config.EMAIL_RECIPIENT, msg.as_string())
    return True
