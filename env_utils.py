import os

from dotenv import load_dotenv

load_dotenv(override=True)
DEEPSEEK_KEY = os.getenv("DEEPSEEK_KEY")
DEEPSEEK_URL = os.getenv("DEEPSEEK_BASE_URL")