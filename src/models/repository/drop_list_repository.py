from src.modules.utils import json, Path, Dict
from src.models.entities.card_drop import CardDrop
from src.models.entities.drop_list import DropList
from src.models.entities.universal_drop_list import UniversalDroplist


class DroplistJsonRepository:
    def __init__(self, path: Path):
        self.path = path

    def load(
        self,
    ) -> tuple[UniversalDroplist, Dict[int, DropList]]:
        data = json.loads(self.path.read_text(encoding="utf-8"))

        universal = UniversalDroplist(
            cards=[
                CardDrop(
                    card_id=item["card_id"],
                    prob_min=item.get("prob_min"),
                    prob_max=item.get("prob_max"),
                    prob_current=item["prob_current"],
                )
                for item in data.get("universal", [])
            ]
        )

        droplists: Dict[int, DropList] = {}

        for duelist_id_str, cards in data.get("duelists", {}).items():
            duelist_id = int(duelist_id_str)
            droplists[duelist_id] = DropList(
                duelist_id=duelist_id,
                cards=[
                    CardDrop(
                        card_id=item["card_id"],
                        prob_min=item.get("prob_min"),
                        prob_max=item.get("prob_max"),
                        prob_current=item["prob_current"],
                    )
                    for item in cards
                ],
            )

        return universal, droplists

    def save(
        self,
        universal: UniversalDroplist,
        droplists: Dict[int, DropList],
    ) -> None:
        data = {
            "universal": [
                self._serialize_card(card)
                for card in universal.cards
            ],
            "duelists": {
                str(duelist_id): [
                    self._serialize_card(card)
                    for card in droplist.cards
                ]
                for duelist_id, droplist in droplists.items()
            },
        }

        self.path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

    @staticmethod
    def _serialize_card(card: CardDrop) -> dict:
        return {
            "card_id": card.card_id,
            "prob_min": card.prob_min,
            "prob_max": card.prob_max,
            "prob_current": card.prob_current,
        }
