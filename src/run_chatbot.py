# src/run_chatbot.py
from data.crypto_db import crypto_db
from src.crypto_chatbot import CryptoBuddy

def main():
    bot = CryptoBuddy(crypto_db)
    print("CryptoBuddy: Hey! Ask me about trending or sustainable cryptos. Type 'quit' to exit.")
    while True:
        q = input("You: ")
        if q.lower() in ("quit","exit"):
            print("CryptoBuddy: Bye — and remember: this isn't financial advice!")
            break
        print("CryptoBuddy:", bot.respond(q))

if __name__ == "__main__":
    main()
