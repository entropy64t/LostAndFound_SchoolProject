import os

from pathlib import Path
from dotenv import load_dotenv

basedir = Path(__file__).resolve().parent

# Load local .env if available.
load_dotenv(basedir.parent / ".env")

# Flask application
APP_NAME = "Lost&Found"
TIMEZONE = os.environ["TIMEZONE"]
DB_URI = os.environ["DB_URI"]
SECRET_KEY = os.environ["SECRET_KEY"]

# Email sending
RESEND_API = os.environ["RESEND_API"]
SENDER_EMAIL_DOMAIN = os.environ["SENDER_EMAIL_DOMAIN"]
# Fallback email sending
FALLBACK_SENDER_ADDRESS = os.environ["FALLBACK_SENDER_ADDRESS"]
FALLBACK_SENDER_PASSWORD = os.environ["FALLBACK_SENDER_PASSWORD"]

# User email domain verification
USER_EMAIL_DOMAIN = os.environ["USER_EMAIL_DOMAIN"]
EMAIL_WHITELIST = os.getenv("EMAIL_WHITELIST", "")
