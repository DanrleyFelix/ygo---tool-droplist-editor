from src.modules.utils import dataclass


@dataclass
class Card:
    id: int
    name: str
    atk: int
    defense: int
    attribute: int
    type: int
    level: int


@dataclass
class Drop:
    card_id: int
    chance: int


@dataclass
class Duelist:
    id: int
    drops: list[Drop]
