from src.modules.utils import Iterable, List
from src.models.entities.card_drop import CardDrop


class UniversalDroplist:
    def __init__(self, drops: Iterable[CardDrop]):
        self.drops: List[CardDrop] = list(drops)

    def cards_that_can_decrease(self) -> list[CardDrop]:
        return [card for card in self.drops if card.can_decrease()]

    def cards_that_can_increase(self) -> list[CardDrop]:
        return [card for card in self.drops if card.can_increase()]

    def total_probability(self) -> int:
        return sum(card.prob_current for card in self.drops)

    def __iter__(self):
        return iter(self.drops)
