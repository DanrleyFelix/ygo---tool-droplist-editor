from src.modules.utils import struct
from src.external.iso.constants import *


class WAWritter:
    def __init__(self, path: str):
        with open(path, "rb") as f:
            self.data = bytearray(f.read())

    def write_card_stats(self, index: int, atk: int, defense: int):
        offset = CARD_TABLE_OFFSET + (index * CARD_SIZE)

        struct.pack_into("<H", self.data, offset + 0x02, atk)
        struct.pack_into("<H", self.data, offset + 0x04, defense)

    def save(self, path: str):
        with open(path, "wb") as f:
            f.write(self.data)
