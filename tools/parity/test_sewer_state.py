"""Bounds and independently regenerated floors for the host-only model."""
import unittest
from sewer_state import BITS, SIZE, pack, restore, unpack


class SewerStateTests(unittest.TestCase):
    def test_limit(self):
        image = pack((0, 0, 0, BITS), (0, 0, 0, 1 << (BITS-1)))
        self.assertEqual(len(image), 57)
        self.assertEqual(image[-1], 128)
        self.assertEqual(restore(image, 4, bytes([2])*BITS + bytes(1024-BITS))[BITS-1], 1)
        self.assertEqual(restore(image, 1, bytes(1024)), bytes(1024))
        for widths, masks in [
            ((0, 0, 0, BITS+1), (0,)*4), ((0,)*4, (1, 0, 0, 0)),
            ((1,)*4, (2, 0, 0, 0)), ((1,)*4, (-1, 0, 0, 0)),
            ((0, 0, 0, -1), (0,)*4), ((0,)*3, (0,)*4),
            ((0,)*4, (0,)*5),
        ]:
            with self.assertRaises(ValueError):
                pack(widths, masks)

    def test_known_bits(self):
        image = pack((3, 5, 0, 2), (5, 17, 0, 2))
        self.assertEqual(image[:10].hex(), "00030005000000028d02")
        raw = bytes([4, 2, 9, 2, 2, 1]) + bytes(1018)
        self.assertEqual(restore(image, 1, raw)[:6], bytes([4, 1, 9, 2, 1, 1]))
        self.assertEqual(restore(image, 4, bytes(1022)+b"\x02\x02")[-2:], b"\x02\x01")

    def test_bad_image(self):
        for bad in (bytes(SIZE-1), bytes(SIZE+1), bytes(SIZE-1)+b"\1", b"\xff"+bytes(SIZE-1)):
            with self.assertRaises(ValueError):
                unpack(bad)
        for depth, raw in [(0, bytes(1024)), (5, bytes(1024)), (1, bytes(1023)),
                           (4, bytes(1023)+b"\2")]:
            with self.assertRaises(ValueError):
                restore(bytes(SIZE), depth, raw)

    def test_every_bit(self):
        raw = b"\2"*98 + bytes(926)
        for bit in range(BITS):
            owner, cell = divmod(bit, 98)
            masks = [0]*4
            masks[owner] = 1 << cell
            image = pack((98,)*4, masks)
            for d in range(4):
                expected = bytearray(raw)
                if d == owner:
                    expected[cell] = 1
                self.assertEqual(restore(image, d+1, raw), expected)


if __name__ == "__main__":
    unittest.main()
