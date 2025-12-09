from langfuse import observe
from .base import TarotSpread
from ..models.deck import TarotDeck


@observe
class ClassicThreeSpread(TarotSpread):
    name = "классическая 3"
    positions = ["Прошлое", "Настоящее", "Будущее"]

    def draw(self) -> str:
        result = {}
        used: set[str] = set()

        for pos in self.positions:
            card = self.deck.pull_unique(used)
            result[pos] = card
            used.add(card["name"])
        output = "".join(
            [
                f"{p}: {c['name']} ({
                    'Прямая' if c['orientation'] == 'upright' else 'Перевернутая'
                }). Значение: {c['meaning']} "
                for p, c in result.items()
            ]
        )
        return output
