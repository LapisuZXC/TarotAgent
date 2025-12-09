from abc import ABC, abstractmethod
from typing import Any
from ..models.deck import TarotDeck


class TarotSpread(ABC):
    name: str = ""
    positions: list[str] = []

    def __init__(self, deck: TarotDeck) -> None:
        self.deck = deck

    @abstractmethod
    def draw(self) -> Any:
        pass
