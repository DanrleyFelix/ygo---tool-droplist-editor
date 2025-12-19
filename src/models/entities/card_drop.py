from modules.utils import Optional

PROB_MAX_DEFAULT = 2048


class CardDrop:
  def __init__(
    self,
    id: int,
    name: Optional[str] = None,
    atk: Optional[int] = None,
    defense: Optional[int] = None,
    attribute: Optional[str] = None,
    type_: Optional[str] = None,
    rarity: Optional[str] = None,
    gender: Optional[str] = None,
    prob_min: Optional[int] = None,
    prob_max: Optional[int] = None,
    prob_current: int = 0,
  ):
    self.id = id
    self.name = name
    self.atk = atk
    self.defense = defense
    self.attribute = attribute
    self.type = type_
    self.rarity = rarity
    self.gender = gender

    self.prob_min = prob_min
    self.prob_max = prob_max
    self.prob_current = prob_current

    self._validate()

  def _validate(self) -> None:
      
    if self.prob_current < 0:
          self.prob_current = 0
    
    if self.prob_current > PROB_MAX_DEFAULT:
      self.prob_current = PROB_MAX_DEFAULT

    if self.prob_min is not None:
        if self.prob_min < 0:
            self.prob_min = 0
        if self.prob_min > PROB_MAX_DEFAULT:
            self.prob_min = PROB_MAX_DEFAULT

    if self.prob_max is not None:
      if self.prob_max < 0:
          self.prob_max = None
      if self.prob_max > PROB_MAX_DEFAULT:
          self.prob_max = PROB_MAX_DEFAULT

    if self.prob_min is not None and self.prob_max is not None:
        if self.prob_min > self.prob_max:
            self.prob_max = self.prob_min

    if self.prob_min is not None and self.prob_current < self.prob_min:
        self.prob_current = self.prob_min

    if self.prob_max is not None and self.prob_current > self.prob_max:
        self.prob_current = self.prob_max


  def can_decrease(self) -> bool:
        return self.prob_min is not None and self.prob_current > self.prob_min

  def can_increase(self) -> bool:
    return self.prob_max is not None and self.prob_max > 0 and self.prob_current < self.prob_max


  def decrease(self, value: int) -> int:
      if value <= 0 or not self.can_decrease():
          return 0

      target = self.prob_current - value

      if self.prob_min is not None and target < self.prob_min:
          reduced = self.prob_current - self.prob_min
          self.prob_current = self.prob_min
          return reduced

      self.prob_current = target
      return value

  def increase(self, value: int) -> int:
      if value <= 0 or not self.can_increase():
          return 0

      available = self.prob_max - self.prob_current
      added = min(value, available)
      self.prob_current += added
      return added
