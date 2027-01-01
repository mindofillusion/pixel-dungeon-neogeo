"""PD68 floor codec. Reference implementation independent of 68000 shifts."""
import struct
import zlib

SIZE = 832
M5 = b"PIXEL DUNGEON M5    PD68\0\5\0\5IR68"
M6 = b"PIXEL DUNGEON M6    PD68\0\6\0\6IR68"
CAMPAIGN = b"PIXEL DUNGEON M6    PD68\0\6\0\7IR68"
NATURE = b"PIXEL DUNGEON M6    PD68\0\6\0\x08IR68"
LAYOUTS = {11: CAMPAIGN, 12: NATURE}
ACTIVE = b"PIXEL DUNGEON M6    PD68\0\6\0\5IR68"
OLD = struct.Struct(">HHBBBB4H4B")
NEW = struct.Struct(">6B4H")


def checked(data):
    if len(data) != SIZE:
        raise ValueError("size")
    if checksum(data) != data[56:60]:
        raise ValueError("CRC")
    return data


def checksum(data):
    return zlib.crc32(data[:56]+data[60:]).to_bytes(4, "big")


def pack_floor(record):
    opened, flags, dead, left, right, phase, *mobs = OLD.unpack(record)
    if opened > 7 or flags & 0x9000 or max(left, right) > 2:
        raise ValueError("flags")
    positions, health = mobs[:4], mobs[4:]
    if max(positions) > 1023:
        raise ValueError("position")
    high = sum((hp // 64) << (6-2*i) for i, hp in enumerate(health))
    return NEW.pack(dead, opened + 8*left + 32*right, *divmod(flags, 256),
                    phase, high, *(pos + (hp % 64)*1024
                                   for pos, hp in zip(positions, health)))


def unpack_floor(data):
    dead, fields, a, b, phase, high, *mobs = NEW.unpack(data)
    if fields & 128 or a & 0x90 or fields & 24 == 24 or fields & 96 == 96:
        raise ValueError("flags")
    health = [(x//1024) + 64*((high >> (6-2*i)) & 3) for i, x in enumerate(mobs)]
    return OLD.pack(fields & 7, 256*a+b, dead, fields//8 % 4, fields//32,
                    phase, *(x % 1024 for x in mobs), *health)


def _pack(data):
    checked(data)
    if data[:32] != ACTIVE:
        raise ValueError("expected expanded M6")
    out = bytearray(data)
    out[:32] = M6
    for i in range(26):
        out[280+i*14:294+i*14] = pack_floor(data[280+i*20:300+i*20])
    out[644:800] = bytes(156)
    out[56:60] = checksum(out)
    return bytes(out)


def _unpack(data):
    checked(data)
    if data[:32] != M6 or any(data[644:800]):
        raise ValueError("invalid M6 header or nonzero reserved bytes")
    out = bytearray(data)
    out[:32] = ACTIVE
    for i in range(26):
        out[280+i*20:300+i*20] = unpack_floor(data[280+i*14:294+i*14])
    out[56:60] = checksum(out)
    return bytes(out)


def pack(data):
    if checked(data)[169] >= 11:
        raise ValueError("use pack_campaign with the door and fall state")
    return _pack(data)


def unpack(data):
    if checked(data)[169] >= 11:
        raise ValueError("use unpack_campaign for campaign layouts")
    return _unpack(data)


def pack_campaign(data, doors, slow):
    """The expanded 832-byte block alone cannot describe this layout."""
    if checked(data)[169] not in LAYOUTS or len(doors) != 140 or not 0 <= slow <= 10:
        raise ValueError("campaign fields")
    out = bytearray(_pack(data))
    out[:32] = LAYOUTS[data[169]]
    out[644:784] = doors
    out[784:786] = slow.to_bytes(2, "big")
    out[56:60] = checksum(out)
    return bytes(out)


def unpack_campaign(data):
    checked(data)
    slow = int.from_bytes(data[784:786], "big")
    if data[:32] != LAYOUTS.get(data[169]) or slow > 10 or any(data[786:800]):
        raise ValueError("campaign header, duration or padding")
    block = bytearray(data)
    block[:32] = M6
    block[644:800] = bytes(156)
    block[56:60] = checksum(block)
    return _unpack(block), bytes(data[644:784]), slow
