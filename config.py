import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

CHECK_INTERVAL = 15
MAX_PRICE = 99999
TARGET_SIZES = []
ADMIN_ID = 0
ACCESS_CODE = "1234"