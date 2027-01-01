"""Cross-check campaign geometry against verify-atlas-reference.sh output.

Use native Geolith dumps in 4096-seed shards, each comprising 26 floors.
The Java files cover only the 20 generated depths. Separate walkability
from decoration and simulate only the additional weak-floor strips.
"""

import argparse
from collections import Counter
import hashlib
from pathlib import Path
import struct

BLOCK = 4096
NORMAL = bytes(i if i in (4, 5, 7, 8, 12) else 1 for i in range(256))
GATES = {1: 1, 5: 5, 6: 4, 9: 12, 10: 12, 11: 12, 13: 1}


def merge(board, a, b):
    x, y = max(a[0], b[0]), max(a[1], b[1])
    right, bottom = min(a[2], b[2]), min(a[3], b[3])
    if x == right:
        for i in range(y + 1, bottom):
            board[32 * i + x] = 1
    else:
        assert y == bottom
        for i in range(x + 1, right):
            board[32 * y + i] = 1


def weak(board, room, x, y, rng):
    # WeakFloorPainter.paint with the projection's post-carve RNG.
    left, top, right, bottom, kind = room
    assert kind == 9
    horizontal = x in (left, right)
    if horizontal:
        rows, span = range(top + 1, bottom), right - left - 1
    else:
        assert y in (top, bottom)
        rows, span = range(left + 1, right), bottom - top - 1
    for row in rows:
        rng = (rng * 25173 + 13849) % 65536
        length = 1 + (rng * (span - 1) // 65536)
        for offset in range(length + 1, span + 1):
            if horizontal:
                pos = row * 32 + (left + offset if x == left else right - offset)
            else:
                pos = row + 32 * (top + offset if y == top else bottom - offset)
            board[pos] = 12


def check(atlas, geometry, access, raw, seed, depth, stats):
    a = atlas.read(30)
    header = access.read(10)
    s, d, rng = struct.unpack(">HHH", geometry.read(6))
    assert (
        (seed, depth)
        == (s, d)
        == struct.unpack_from(">HB", a)
        == struct.unpack_from(">HB", header)
    )
    board = bytearray(geometry.read(1024))
    n, m = struct.unpack_from(">HH", a, 8)
    assert header[3] == m
    rooms = list(struct.iter_unpack("5B", atlas.read(5 * n)))
    edges = struct.iter_unpack("4B", atlas.read(4 * m))
    policy = access.read(m)
    strips = 0
    for code, (i, j, x, y) in zip(policy, edges, strict=True):
        if code == 12:
            merge(board, rooms[i], rooms[j])
            stats["merges"] += 1
        else:
            board[32 * y + x] = GATES[code]
        for k in (i, j):
            if rooms[k][4] == 9:
                weak(board, rooms[k], x, y, rng)
                strips += 1
    assert strips == a[15]
    stats["weak"] += strips
    actual = raw.translate(NORMAL)
    if actual != board:
        delta = [(i, x, y) for i, (x, y) in enumerate(zip(board, actual)) if x != y]
        raise AssertionError((seed, depth, delta[:10]))
    # Guaranteed drops share the key/potion pickup code in the live map.
    # Repeated coordinates may be resolved into different free cells.
    drops = header[8] + header[9]
    cells = struct.unpack(f">{drops}H", access.read(2 * drops))
    assert all(raw[p] == 36 for p in cells), (seed, depth, cells)
    stats["drops"] += drops
    stats["duplicates"] += drops - len(set(cells))
    assert len(access.read(4)) == 4
    stats["floors"] += 1


def run(reference, traces, seeds):
    if not __debug__ or not 1 <= seeds <= 65536:
        raise ValueError("Invalid run")
    stats = Counter()
    with (reference / "atlas.bin").open("rb") as atlas, (reference / "fullmap.bin").open(
        "rb"
    ) as geometry, (reference / "policy.bin").open("rb") as access:
        for base in range(0, seeds, BLOCK):
            digest = hashlib.sha256()
            with (traces / f"{base}.bin").open("rb") as f:
                for seed in range(base, min(base + BLOCK, seeds)):
                    for depth in range(1, 27):
                        raw = f.read(1024)
                        assert len(raw) == 1024, (seed, depth)
                        digest.update(raw)
                        if depth % 5 and depth < 26:
                            check(atlas, geometry, access, raw, seed, depth, stats)
                if seed - base + 1 == BLOCK:
                    assert not f.read(1)
            print(base, seed, digest.hexdigest(), flush=True)
        if seeds == 65536:
            assert not (atlas.read(1) or geometry.read(1) or access.read(1))
    print("PASS", seeds, sorted(stats.items()))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("reference", type=Path)
    cli.add_argument("traces", type=Path)
    cli.add_argument("--seeds", type=int, default=65536)
    run(**vars(cli.parse_args()))
