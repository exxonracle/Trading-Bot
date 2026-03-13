import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import logger



load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

BASE_URL = "https://testnet.binancefuture.com"


def get_client():
    try:
        client = Client(API_KEY, API_SECRET)

 
        client.FUTURES_URL = BASE_URL

        logger.info("Binance client initialized successfully")

        return client

    except Exception as e:
        logger.error(f"Failed to initialize Binance client: {str(e)}")
        raise