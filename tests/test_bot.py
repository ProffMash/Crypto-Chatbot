from data.crypto_db import crypto_db
from src.crypto_chatbot import CryptoBuddy

def test_most_sustainable():
    bot = CryptoBuddy(crypto_db)
    assert bot.most_sustainable() == "Cardano"

def test_trending_has_bitcoin():
    bot = CryptoBuddy(crypto_db)
    assert "Bitcoin" in bot.trending_coins()
