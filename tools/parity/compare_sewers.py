"""Audit initial terrain changes between the two M207 campaigns."""
import argparse
from collections import Counter
import hashlib
from pathlib import Path

CHECKS = Path(__file__).resolve().parents[2] / "Validation"
CELLS = 1024
DEPTHS = 26
BATCH = 4096
GARDENS = (3, 8, 13, 18, 23)
OFFSET = {2, 30, 32, 34}
PASSABLE = {1, 2, 9}


def digests(tag):
    rows = (CHECKS / tag / "matrix.txt").read_text().splitlines()[1:17]
    return {int(row.split()[0]): row.split()[6] for row in rows}


def read(directory, base, expected):
    data = (directory / f"{base}.bin").read_bytes()
    if len(data) != BATCH*DEPTHS*CELLS or hashlib.sha256(data).hexdigest() != expected[base]:
        raise ValueError(f"{directory}: unexpected terrain at {base}")
    return data


def difference(old, new, depth):
    if len(old) != CELLS or len(new) != CELLS or not 1 <= depth <= DEPTHS:
        raise ValueError("Invalid floor")
    if old == new:
        return Counter()
    if depth > 4:
        if depth not in GARDENS or old.count(41) != 1:
            raise ValueError("Unexpected change outside the sewers or missing garden")
        plant = old.index(41)
        for pos, (a, b) in enumerate(zip(old, new)):
            if a != b and ((a, b) != (2, 1) or abs(pos-plant) not in OFFSET):
                raise ValueError(f"Unexpected garden change at {pos} ({a} -> {b})")
    counts = Counter((a, b) for a, b in zip(old, new) if a != b)
    if any(a not in PASSABLE or b not in PASSABLE for a, b in counts):
        raise ValueError(f"Changed protected terrain {counts}")
    return counts


def audit(classic, sewers):
    totals = Counter()
    changed = Counter()
    cells = Counter()
    before = digests("M207-Campaign")
    after = digests("M207-Sewers")
    for base in range(0, 65536, BATCH):
        older = read(classic, base, before)
        newer = read(sewers, base, after)
        for p in range(0, len(older), CELLS):
            i, d = divmod(p//CELLS, DEPTHS)
            try:
                changes = difference(older[p:p+CELLS], newer[p:p+CELLS], d+1)
            except ValueError as exc:
                raise ValueError(f"Seed {base+i}, floor {d+1}") from exc
            if changes:
                changed[d+1] += 1
                cells[d+1] += changes.total()
                totals.update(changes)
    print("depth changed_floors changed_cells")
    for d in range(1, DEPTHS+1):
        print(d, changed[d], cells[d])
    print("before after count")
    for (a, b), n in sorted(totals.items()):
        print(a, b, n)
    print("PASS", 65536*DEPTHS, "floors", changed.total(), "changed", totals.total(), "cells")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("classic", type=Path)
    cli.add_argument("sewers", type=Path)
    audit(**vars(cli.parse_args()))
