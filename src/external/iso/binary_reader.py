from src.modules.utils import struct


class BinaryReader:
    def __init__(self, data: bytes):
        self.data = data

    def u8(self, offset: int) -> int:
        return self.data[offset]

    def u16(self, offset: int) -> int:
        return struct.unpack_from("<H", self.data, offset)[0]

    def u32(self, offset: int) -> int:
        return struct.unpack_from("<I", self.data, offset)[0]

    def read_string(self, offset: int) -> str:
        chars = []
        while self.data[offset] != 0x00:
            chars.append(chr(self.data[offset]))
            offset += 1
        return "".join(chars)
