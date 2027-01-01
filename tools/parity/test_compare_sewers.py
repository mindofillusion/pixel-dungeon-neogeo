"""Guard the terrain-only comparison against false positives and negatives."""
import unittest
from compare_sewers import difference


class Changes(unittest.TestCase):
    def setUp(self):
        self.old = bytearray([1]*1024)
        self.old[321] = 41
        self.old[353] = 2

    def test_sewer(self):
        new = self.old.copy()
        new[353] = 9
        self.assertEqual(difference(self.old, new, 4), {(2, 9): 1})
        for d in (5, 6, 8, 21, 25, 26):
            with self.assertRaises(ValueError):
                difference(self.old, new, d)

    def test_garden(self):
        new = self.old.copy()
        new[353] = 1
        for d in (8, 13, 18, 23):
            self.assertEqual(difference(self.old, new, d), {(2, 1): 1})
            self.assertFalse(difference(new, new, d))
            with self.assertRaises(ValueError):
                difference(new, self.old, d)
        self.old[501] = 2
        with self.assertRaises(ValueError):
            difference(self.old, new, 8)

    def test_protected(self):
        for tile in (4, 5, 7, 8, 10, 12, 24, 36, 41):
            new = self.old.copy()
            new[353] = tile
            with self.assertRaises(ValueError):
                difference(self.old, new, 1)
        with self.assertRaises(ValueError):
            difference(self.old[:512], self.old, 3)


if __name__ == "__main__":
    unittest.main()
