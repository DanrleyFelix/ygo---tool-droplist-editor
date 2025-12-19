from src.modules.utils import Iterable, List
from src.models.entities.card_drop import CardDrop


class DropList:

  def __init__(
      self,
      duelist_id: int,
      duelist_name: str,
      drops: Iterable[CardDrop],
      total_cards: int = 722):
    
    self.duelist_id = duelist_id
    self.duelist_name = duelist_name
    self.drops: List[CardDrop] = list(drops)
    self.total_cards = total_cards

  def total_probability(self) -> int:
    return sum(card.prob_current for card in self.drops)

  def get_by_card_id(self, card_id: int) -> CardDrop | None:
    for card in self.drops:
        if card.id == card_id:
            return card
    return None

  def cards_that_can_decrease(self) -> list[CardDrop]:
    return [card for card in self.drops if card.can_decrease()]
  
  def missing_card_ids(self) -> list[int]:
    existing_ids = {card.id for card in self.drops}
    return [card_id for card_id in range(1, self.total_cards + 1) if card_id not in existing_ids]

  def cards_that_can_increase(self) -> list[CardDrop]:
    return [card for card in self.drops if card.can_increase()]

  def __iter__(self):
    return iter(self.drops)

  def __len__(self):
    return len(self.drops)
