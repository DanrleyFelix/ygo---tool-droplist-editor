from src.external.iso.binary_reader import BinaryReader
from src.external.iso.constants import *
from src.external.iso.models import Card, Duelist, Drop


class WAParser:
    def __init__(self, path: str):
        with open(path, "rb") as f:
            self.reader = BinaryReader(f.read())

        self.names = self._load_names()

    def _load_names(self) -> list[str]:
        names = []
        offset = NAME_TABLE_OFFSET

        for _ in range(TOTAL_CARDS):
            name = self.reader.read_string(offset)
            names.append(name)
            offset += len(name) + 1

        return names

    def load_cards(self) -> list[Card]:
        cards = []

        for i in range(TOTAL_CARDS):
            offset = CARD_TABLE_OFFSET + (i * CARD_SIZE)

            card_id = self.reader.u16(offset)
            atk = self.reader.u16(offset + 0x02)
            defense = self.reader.u16(offset + 0x04)
            attribute = self.reader.u8(offset + 0x06)
            type_ = self.reader.u8(offset + 0x07)
            name_id = self.reader.u16(offset + 0x08)
            level = self.reader.u8(offset + 0x0E)

            cards.append(
                Card(
                    id=card_id,
                    name=self.names[name_id],
                    atk=atk,
                    defense=defense,
                    attribute=attribute,
                    type=type_,
                    level=level,
                )
            )

        return cards


class SLUSParser:
    def __init__(self, path: str):
        with open(path, "rb") as f:
            self.reader = BinaryReader(f.read())

    def load_duelists(self) -> list[Duelist]:
        duelists = []

        for i in range(TOTAL_DUELISTS):
            entry_offset = DUELIST_TABLE_OFFSET + (i * DUELIST_ENTRY_SIZE)

            duelist_id = self.reader.u16(entry_offset)
            drop_ptr = self.reader.u16(entry_offset + 0x02)

            drops = self._load_drops(drop_ptr)
            duelists.append(Duelist(duelist_id, drops))

        return duelists

    def _load_drops(self, relative_offset: int) -> list[Drop]:
        drops = []
        offset = DROP_BASE_OFFSET + relative_offset

        while True:
            card_id = self.reader.u16(offset)
            chance = self.reader.u16(offset + 2)

            if card_id == 0xFFFF:
                break

            drops.append(Drop(card_id, chance))
            offset += 4

        return drops