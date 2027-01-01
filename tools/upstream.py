"""Compare a Watabou source ZIP to the last reviewed snapshot. No extraction."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import zipfile

HERE = Path(__file__).resolve().parent
BASELINE = HERE / "upstream.json"
JAVA = "src/com/watabou/pixeldungeon/"
# Exact paths only. Review changes here manually even though they have no
# runtime counterpart. New files must never silently inherit an exclusion.
EXTERNAL = {
    ".gitignore": "repository metadata",
    "LICENSE.txt": "licensing review",
    "README.md": "documentation and attribution",
    "AndroidManifest.xml": "Android packaging and version",
    "res/values/strings.xml": "Android labels",
    **{f"res/drawable-{dpi}/ic_launcher.png": "Android launcher icon"
       for dpi in ("mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi")},
}


def snapshot(path):
    files = {}
    with zipfile.ZipFile(path) as archive:
        members = [m for m in archive.infolist() if not m.is_dir()]
        if sum(m.file_size for m in members) > 256 * 1024 * 1024:
            raise ValueError("Unexpected source size (>256 MiB)")
        roots = {m.filename.split("/")[0] for m in members}
        for member in members:
            name = member.filename
            if (any(p in ("", ".", "..") for p in name.split("/")) or
                    "\\" in name or not name.isprintable()):
                raise ValueError(f"Invalid source path {name!r}")
            if len(roots) == 1:
                name = name.partition("/")[2]
            if name in files:
                raise ValueError(f"Duplicate path {name!r}")
            files[name] = archive.read(member)
        if JAVA + "Dungeon.java" not in files:
            raise ValueError("Expected the Pixel Dungeon source tree")
        comment = archive.comment
    revision = comment.decode() if re.fullmatch(b"[0-9a-f]{40}", comment) else None
    return {"revision": revision, "files": {
        k: hashlib.sha256(v).hexdigest() for k, v in sorted(files.items())
    }}, files


def affected(path):
    name = path.removeprefix(JAVA)
    return [entry for entry in RULES if any(
        name.startswith(key) if key.endswith("/") else name == key
        for key in entry["paths"])]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    opt = parser.add_mutually_exclusive_group()
    opt.add_argument("--previous", type=Path, help="include unified text diffs against verified old ZIP")
    opt.add_argument("--snapshot", action="store_true", help="print candidate JSON for later review")
    args = parser.parse_args()
    current, data = snapshot(args.archive)
    if args.snapshot:
        print(json.dumps(current, indent=2, ensure_ascii=False))
        return
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    if args.previous:
        previous, before = snapshot(args.previous)
        if previous["files"] != baseline["files"]:
            raise SystemExit("Previous ZIP differs from the reviewed baseline")
    old, new = baseline["files"], current["files"]
    changes = [p for p in sorted(old.keys() | new.keys()) if old.get(p) != new.get(p)]
    print(baseline["revision"], "->", current["revision"], len(changes), "changes")
    for path in changes:
        status = "A" if path not in old else "D" if path not in new else "M"
        print(status, path)
        rules = affected(path)
        if path in EXTERNAL:
            print("  REVIEW:", EXTERNAL[path])
        elif not rules:
            print("  REVIEW: unmapped")
        if status == "A" and rules:
            print("  REVIEW: new file, verify inferred dependencies")
        for rule in rules:
            print(" ", rule["area"], "->", *rule["targets"], *rule.get("files", ()),
                  "|", *rule["tests"], *rule.get("checks", ()))
        if args.previous and Path(path).suffix.lower() in {".java", ".xml", ".txt", ".md", ".properties"}:
            a = before.get(path, b"").decode("utf-8", "replace").splitlines()
            b = data.get(path, b"").decode("utf-8", "replace").splitlines()
            for line in difflib.unified_diff(a, b, "a/"+path, "b/"+path, lineterm=""):
                print(line)


RULES = json.loads((HERE / "upstream-map.json").read_text(encoding="utf-8"))
if __name__ == "__main__":
    main()
