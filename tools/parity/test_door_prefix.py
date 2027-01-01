"""Negative and boundary cases for the host design, not the live card codec."""
import unittest
from door_prefix import encode, decode, worst


class PrefixTests(unittest.TestCase):
    def test_positions(self):
        for i in range(140):
            for v in (1, 128, 255):
                raw = bytearray(140)
                raw[i] = v
                self.assertEqual(decode(encode(raw)), raw)

    def test_maximum(self):
        raw = bytes([255])*89 + bytes(51)
        self.assertEqual(decode(encode(raw)), raw)
        with self.assertRaises(ValueError):
            encode(bytes([255])*90 + bytes(50))
        self.assertEqual(worst(28), worst(29))
        self.assertEqual(worst(29), bytes([255])*7)
        with self.assertRaises(ValueError):
            worst(30)

    def test_padding(self):
        image = encode(bytes(140))
        self.assertEqual(len(image), 97)
        self.assertEqual(decode(image), bytes(140))
        for i in range(len(image)):
            bad = bytearray(image)
            bad[i] ^= 1
            with self.assertRaises(ValueError):
                decode(bad)
        for bad in (image[1:], image+b"\0", b"\xff"*7+b"\xf0"+bytes([1])*89):
            with self.assertRaises(ValueError):
                decode(bad)

    def test_same_total_different_index(self):
        a = b"\1\0\2" + bytes(137)
        b = b"\1" + bytes(6) + b"\0\2" + bytes(131)
        self.assertEqual(encode(a)[8:], encode(b)[8:])
        self.assertNotEqual(encode(a)[:8], encode(b)[:8])
        self.assertEqual(decode(encode(a)), a)
        self.assertEqual(decode(encode(b)), b)


if __name__ == "__main__":
    unittest.main()
