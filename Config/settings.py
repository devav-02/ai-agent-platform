from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv(   # THIS IS BASICALLY LOADING THE API FOR GEMINI
    "GEMINI_API_KEY"
)

TELEGRAM_BOT_TOKEN = os.getenv(  # THIS IS FOR LOADING THE API FOR TELGRAM TOKEN
    "TELEGRAM_BOT_TOKEN"
)