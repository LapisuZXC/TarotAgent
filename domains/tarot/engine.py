from .models.deck import TarotDeck
from .spreads.classic3 import ClassicThreeSpread
from langfuse import observe


@observe
class TarotEngine:
    spreads = {
        ClassicThreeSpread.name: ClassicThreeSpread,
    }

    def perform_spread(self, spread_name: str = ClassicThreeSpread.name) -> str:
        deck = TarotDeck()

        if spread_name not in self.spreads:
            raise ValueError(f"Неизвестный Расклад {spread_name}")

        spread_class = self.spreads[spread_name]
        spread = spread_class(deck)
        return spread.draw()
