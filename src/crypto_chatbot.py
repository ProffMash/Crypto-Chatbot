# src/crypto_chatbot.py
import re
from typing import Dict, List

# helper scoring maps
TREND_SCORE = {"rising": 1.0, "stable": 0.5, "falling": 0.0}
CAP_SCORE = {"high": 1.0, "medium": 0.6, "low": 0.3}
ENERGY_SCORE = {"low": 1.0, "medium": 0.6, "high": 0.2}


class CryptoBuddy:
    def __init__(self, crypto_db: Dict[str, Dict]):
        self.db = crypto_db

    def _profitability_score(self, coin: str) -> float:
        c = self.db[coin]
        return TREND_SCORE.get(c.get("price_trend","stable"), 0.5) * 0.65 + \
               CAP_SCORE.get(c.get("market_cap","medium"), 0.6) * 0.35

    def _sustainability_score(self, coin: str) -> float:
        c = self.db[coin]
        # combine explicit sustainability + energy profile
        energy = ENERGY_SCORE.get(c.get("energy_use","medium"), 0.6)
        return (c.get("sustainability_score", 5.0) / 10.0) * 0.7 + energy * 0.3

    def _overall_score(self, coin: str, w_profit=0.6, w_sustain=0.4) -> float:
        return w_profit * self._profitability_score(coin) + w_sustain * self._sustainability_score(coin)

    def trending_coins(self) -> List[str]:
        return [c for c in self.db if self.db[c].get("price_trend") == "rising"]

    def most_sustainable(self) -> str:
        return max(self.db.keys(), key=lambda c: self._sustainability_score(c))

    def recommend_for_long_term(self) -> str:
        return max(self.db.keys(), key=lambda c: self._overall_score(c))

    def explain(self, coin: str) -> str:
        c = self.db[coin]
        return (f"{coin}: trend={c.get('price_trend')}, market_cap={c.get('market_cap')}, "
                f"energy={c.get('energy_use')}, sustainability_score={c.get('sustainability_score')}")

    def respond(self, user_query: str) -> str:
        q = user_query.lower().strip()
        # simple intent detection
        if any(word in q for word in ["sustainable", "eco", "green", "environment"]):
            rec = self.most_sustainable()
            return f"🌱 Most sustainable: {rec}. {self.explain(rec)}"
        if any(word in q for word in ["trending", "trend", "rising", "up"]):
            coins = self.trending_coins()
            if coins:
                return "📈 Trending up: " + ", ".join(coins)
            return "No coins are currently trending up in the dataset."
        if any(word in q for word in ["long-term", "long term", "buy", "invest"]):
            rec = self.recommend_for_long_term()
            return (f"🔎 For long-term growth I recommend: {rec}. {self.explain(rec)}\n"
                    f"Reason: combined profitability + sustainability score.")
        if any(word in q for word in ["list", "all coins", "show coins"]):
            lines = [self.explain(c) for c in self.db]
            return "Available coins:\n" + "\n".join(lines)

        # fallback: try keywords
        if re.search(r"\b(cardano|ada)\b", q):
            return self.explain("Cardano")
        # final fallback
        return ("I didn't fully understand. Try: 'Which crypto is trending up?', "
                "'What's the most sustainable coin?', or 'Which should I buy for long-term growth?'")
