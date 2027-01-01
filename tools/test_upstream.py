"""Offline contract checks, using tiny synthetic archives."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import upstream


class UpdateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dungeon = upstream.JAVA + "Dungeon.java"
        self.yog = upstream.JAVA + "actors/mobs/Yog.java"
        self.entries = {self.dungeon: "one", self.yog: "before", "assets/old.png": b"old"}
        self.first = self.create("first", self.entries)
        self.base = self.root / "base.json"
        self.base.write_text(json.dumps(upstream.snapshot(self.first)[0]))

    def create(self, name, contents):
        path = self.root / (name + ".zip")
        with zipfile.ZipFile(path, "w") as archive:
            for key, value in contents.items():
                archive.writestr(name + "/" + key, value)
        return path

    def compare(self, *args):
        buf = io.StringIO()
        with patch.object(upstream, "BASELINE", self.base), patch(
            "sys.argv", ["upstream.py", *map(str, args)]
        ), contextlib.redirect_stdout(buf):
            upstream.main()
        return buf.getvalue()

    def test_repack(self):
        other = self.create("new-folder", dict(reversed(list(self.entries.items()))))
        self.assertIn("0 changes", self.compare(other, "--previous", self.first))

    def test_delta(self):
        new = self.create("new", {self.dungeon: "one", self.yog: "after", "unknown": "?"})
        report = self.compare(new, "--previous", self.first)
        for text in ("3 changes", "A unknown", "D assets/old.png", "M "+self.yog,
                     "REVIEW: unmapped", "guardians.inc", "regression201", "-before", "+after"):
            self.assertIn(text, report)
        self.assertNotIn(self.dungeon, report)
        self.assertIn("0 changes", self.compare(self.first))

    def test_wrong_previous(self):
        wrong = self.create("other", {self.dungeon: "one"})
        with self.assertRaises(SystemExit):
            self.compare(self.first, "--previous", wrong)

    def test_paths(self):
        with self.assertRaises(ValueError):
            upstream.snapshot(self.create("bad", {self.dungeon: "one", "../other": "?"}))

    def test_mapping(self):
        src = upstream.HERE.parent / "Sources"
        scenarios = {s.split()[0] for s in (src / "scenarios.txt").read_text().splitlines()}
        for rule in upstream.RULES:
            for target in rule["targets"]:
                self.assertTrue((src / target).is_file(), target)
            self.assertTrue(set(rule["tests"]) <= scenarios, rule)
            for path in rule.get("files", []) + rule.get("checks", []):
                self.assertTrue((src.parent / path).is_file(), path)

    def test_atlas_dependencies(self):
        for path in ("Dungeon.java", "levels/Room.java", "levels/painters/VaultPainter.java"):
            self.assertTrue(any("verify-atlas-reference.sh" in rule.get("checks", [])
                                for rule in upstream.affected(upstream.JAVA + path)), path)

    def test_imported_assets(self):
        baseline = json.loads(upstream.BASELINE.read_text())["files"]
        src = upstream.HERE.parent / "Sources"
        for line in (src / "ASSETS-SHA256.txt").read_text().splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(digest, baseline[name], name)

    def test_baseline_routing(self):
        names = json.loads(upstream.BASELINE.read_text())["files"]
        missing = {p for p in names if not upstream.affected(p)}
        self.assertEqual(missing, set(upstream.EXTERNAL))
        self.assertFalse(any(p.endswith(".java") for p in missing))
        for rule in upstream.RULES:
            for path in rule["paths"]:
                self.assertTrue(any(
                    (p.removeprefix(upstream.JAVA).startswith(path)
                     if path.endswith("/") else p.removeprefix(upstream.JAVA) == path)
                    for p in names), path)

    def test_new_and_external(self):
        new = self.create("new", {**self.entries, "LICENSE.txt": "x",
                          upstream.JAVA + "actors/blobs/NewGas.java": "y"})
        report = self.compare(new)
        self.assertIn("licensing review", report)
        self.assertIn("verify inferred dependencies", report)
        self.assertIn("nuage146", report)


if __name__ == "__main__":
    unittest.main()
