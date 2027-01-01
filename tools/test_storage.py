"""Lossless floor packing, full actor domain and published M5 witnesses."""
from pathlib import Path
import random
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Sources"))
from compact203 import ACTIVE, M5, M6, OLD, checked, checksum, pack, pack_floor, unpack, unpack_floor
from compact203 import CAMPAIGN, NATURE, pack_campaign, unpack_campaign
from lire_carte import extraire, lecture


def payload(records):
    data = bytearray(832)
    data[:32] = ACTIVE
    data[280:800] = b"".join(records)
    data[800:] = bytes(range(32))
    data[56:60] = checksum(data)
    return bytes(data)


class StorageTests(unittest.TestCase):
    def test_campaign(self):
        data = bytearray(payload([bytes(20)] * 26))
        data[169] = 11
        data[60] = 1
        data[56:60] = checksum(data)
        with self.assertRaises(ValueError):
            pack(data)
        doors = bytes(range(140))
        for slow in range(11):
            packed = pack_campaign(data, doors, slow)
            self.assertEqual(len(packed), 832)
            self.assertEqual(packed[:32], CAMPAIGN)
            self.assertEqual(unpack_campaign(packed), (data, doors, slow))
            self.assertIn("M207", lecture(packed))
            self.assertIn(f"slow {slow}", lecture(packed, True))
        for offset, value in [(27, 6), (169, 10), (785, 11), (786, 1), (799, 1)]:
            bad = bytearray(packed)
            bad[offset] = value
            bad[56:60] = checksum(bad)
            with self.assertRaises(ValueError):
                unpack_campaign(bad)
            with self.assertRaises(ValueError):
                lecture(bad)
        for offset in range(644, 786):
            bad = bytearray(packed)
            bad[offset] ^= 128
            with self.assertRaises(ValueError):
                unpack_campaign(bad)

    def test_sewer_versions(self):
        data = bytearray(payload([bytes(20)] * 26))
        data[60] = 4
        for layout, tag in ((11, CAMPAIGN), (12, NATURE)):
            data[169] = layout
            data[56:60] = checksum(data)
            for duration in range(11):
                disk = pack_campaign(data, bytes(range(140)), duration)
                self.assertEqual(disk[:32], tag)
                self.assertEqual(unpack_campaign(disk), (data, bytes(range(140)), duration))
                self.assertEqual("6/8" in lecture(disk), layout == 12)
                self.assertEqual("6/8" in lecture(disk, True), layout == 12)
            for offset, value in [(27, 8 if layout == 11 else 7), (169, 23 - layout),
                                  (169, 13), (169, 10), (784, 1), (786, 1), (799, 255)]:
                bad = bytearray(disk)
                bad[offset] = value
                bad[56:60] = checksum(bad)
                with self.assertRaises(ValueError):
                    unpack_campaign(bad)
                with self.assertRaises(ValueError):
                    lecture(bad)

    def test_domain(self):
        for pos in range(1024):
            for hp in range(256):
                record = OLD.pack(7, 0x6fff, 0x8f, 2, 1, 0x22,
                                  pos, pos^1023, pos^341, pos^682,
                                  hp, hp^255, hp^85, hp^170)
                self.assertEqual(unpack_floor(pack_floor(record)), record)

    def test_flags(self):
        for flags in range(0x7000):
            if flags & 0x1000:
                continue
            record = OLD.pack(flags%8, flags, flags%256, flags%3,
                              (flags//3)%3, flags//256, *([0]*8))
            self.assertEqual(unpack_floor(pack_floor(record)), record)

    def test_full_floor_count(self):
        rng = random.Random(203)
        for _ in range(256):
            data = payload([OLD.pack(rng.randrange(8), rng.getrandbits(15)&0x6fff,
                                     rng.randrange(256), rng.randrange(3), rng.randrange(3),
                                     rng.randrange(35), *[rng.randrange(1024) for i in range(4)],
                                     *rng.randbytes(4)) for i in range(26)])
            compact = pack(data)
            self.assertEqual(len(compact), 832)
            self.assertEqual(compact[644:800], bytes(156))
            self.assertEqual(unpack(compact), data)

    def test_cards(self):
        cards = list((ROOT / "Cartes").rglob("*.mcr"))
        cards += list((ROOT / "tools/geolith/legacy").glob("*.mcr"))
        self.assertGreater(len(cards), 20)
        for path in cards:
            original = extraire(path.read_bytes())
            self.assertEqual(checked(original)[:32], M5)
            data = bytearray(original)
            data[:32] = ACTIVE
            data[56:60] = checksum(data)
            self.assertEqual(unpack(pack(data)), data, path)
            self.assertEqual(lecture(pack(data)), lecture(original), path)

    def test_reject(self):
        raw = payload([bytes(20)]*26)
        for off, value in [(1, 8), (2, 16), (5, 3), (6, 3), (8, 4)]:
            data = bytearray(20)
            data[off] = value
            with self.assertRaises(ValueError):
                pack_floor(data)
        for offset in range(644, 800):
            bad = bytearray(pack(raw))
            bad[offset] = 1
            bad[56:60] = checksum(bad)
            with self.assertRaises(ValueError):
                unpack(bad)
        for off in range(832):
            bad = bytearray(pack(raw))
            bad[off] ^= 1
            with self.assertRaises(ValueError):
                unpack(bad)


if __name__ == "__main__":
    unittest.main()
