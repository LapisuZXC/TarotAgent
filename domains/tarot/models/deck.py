import json
import random


class TarotDeck:
    def __init__(self, path: str = "domains/tarot/data/tarot_full_ru.json") -> None:
        with open(path, "r", encoding="utf-8") as f:
            cards_dict = json.load(f)

        self.cards: list[dict] = [c for cat in cards_dict.values() for c in cat]

    def pull_unique(self, used: set[str]) -> dict:
        """Возвращает случайную карту, не входящую в used (по name).
        orientation — случайно 'upright' или 'reversed'.
        """
        available = [c for c in self.cards if c["name"] not in used]
        if not available:
            raise RuntimeError("В колоде больше нет уникальных карт")

        card = random.choice(available)
        orientation = random.choice(["upright", "reversed"])

        return {
            "name": card["name"],
            "orientation": orientation,
            "meaning": card[orientation],
        }
