"""Fast Atlas checks without a BIOS, JDK or ROM."""
import csv
from pathlib import Path
import tempfile
import unittest

import access_budget as budget
import atlas
import walk
import witness


class AtlasTests(unittest.TestCase):
    def test_door_slots(self):
        spec = budget.layout(bytes([1, 5, 6, 9, 10, 11, 12, 13]))
        self.assertEqual(spec, [2, 2, 2, 1, 1, 1, 1, 1])
        for bits in range(2048):
            data = (bits << 5).to_bytes(2, "big")
            self.assertEqual(budget.pack(spec, budget.unpack(spec, data, 2), 2), data)
        with self.assertRaisesRegex(ValueError, "padding"):
            budget.unpack(spec, bytes([0, 1]), 2)
        with self.assertRaisesRegex(ValueError, "length"):
            budget.unpack(spec, bytes(1), 2)
        with self.assertRaisesRegex(ValueError, "overflow"):
            budget.pack(spec, [0] * len(spec), 1)
        with self.assertRaisesRegex(ValueError, "Invalid field"):
            budget.pack([1], [2], 1)

    def test_indexed_prefix(self):
        image = budget.indexed({1: ([2], [3]), 2: ([1], [1])}, 99)
        self.assertEqual(image[0], 0x11)
        self.assertEqual(image[10:12], bytes([192, 128]))
        self.assertEqual(budget.offsets(image)[3], (12, 0))
        with self.assertRaisesRegex(ValueError, "Index overflow"):
            budget.offsets(bytes([0x90]) + image[1:])
        with self.assertRaisesRegex(ValueError, "trailer"):
            budget.offsets(image[:-1] + bytes([1]))
        with self.assertRaisesRegex(ValueError, "Body overflow"):
            budget.indexed({1: ([2], [3])}, 10)

    def test_depths(self):
        self.assertEqual(atlas.DEPTHS, tuple(d + i for d in (0, 5, 10, 15, 20)
                                            for i in range(1, 5)))

    def test_fingerprints_are_profile_specific(self):
        profiles = [(False, False), (True, False), (False, True)]
        self.assertEqual(len({atlas.fingerprint(0, 65536, *p) for p in profiles}), 3)
        self.assertIsNone(atlas.fingerprint(0, 2048, False, False))
        for mode, expected in zip(profiles[1:], (atlas.SAMPLE, atlas.GATE_SAMPLE)):
            self.assertEqual(atlas.fingerprint(0, 2048, *mode), expected)
            self.assertIsNone(atlas.fingerprint(1, 2049, *mode))

    def test_witness_matrix(self):
        with (atlas.HERE / "witnesses.tsv").open() as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        self.assertEqual([(int(r["seed"]), int(r["depth"])) for r in rows],
                         [(s, d) for s in witness.SEEDS for d in atlas.DEPTHS])
        for r in rows:
            self.assertNotEqual(r["entry"], r["exit"])
            for name in ("rooms_sha256", "map_sha256"):
                self.assertEqual(len(bytes.fromhex(r[name])), 32)
        attempts = {(int(r["seed"]), int(r["depth"])): int(r["attempts"]) for r in rows}
        self.assertEqual(attempts[37857, 16], 59)
        self.assertEqual(attempts[56009, 21], 28)

    def test_refuse_wrong_base_before_assembly(self):
        with tempfile.TemporaryDirectory() as work:
            rom = Path(work, "other.neo")
            rom.write_bytes(b"not the verified ROM")
            output = Path(work, "output.neo")
            with self.assertRaisesRegex(ValueError, "M206"):
                walk.build("absent", rom, output)
            with self.assertRaisesRegex(ValueError, "M201"):
                atlas.build("absent", rom, output, 0, 65536)
            self.assertFalse(output.exists())

    def test_refuse_incomplete_witness_input(self):
        with tempfile.TemporaryDirectory() as work:
            trace = Path(work, "short.bin")
            trace.write_bytes(bytes(16))
            with self.assertRaisesRegex(ValueError, "complete verified trace"):
                witness.main(trace, trace)


if __name__ == "__main__":
    unittest.main()
