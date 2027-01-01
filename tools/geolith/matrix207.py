"""Audit generated campaign floors on a diagnostic ROM with the public core."""

import argparse
import ctypes as C
from collections import Counter
import hashlib
from pathlib import Path
import struct
import time


def reach(t, start):
    queue = [start]
    seen = {start}
    for p in queue:
        for q in (p - 32, p + 32, p - 1, p + 1):
            if q not in seen and t[q] not in (4, 12):
                seen.add(q)
                queue.append(q)
    return seen


def check(page, seed, depth, stats):
    s = struct.unpack_from(">64H", page)
    assert (s[8], s[2]) == (seed, depth), s
    anchors = struct.unpack_from(">24H", page, 128)
    t = bytearray(page[640:1664])
    holes = page[1664:2688]
    start, end = s[22:24]
    assert start == s[1] and start != end and t[start] == 7, s
    if depth == 26:
        assert t[end] == 28 and end in reach(t, start)
        return t
    assert t[end] == 8
    for side in t[:32], t[-32:], t[::32], t[31::32]:
        assert set(side) == {4}, side
    if depth % 5 == 0:
        assert not anchors[0] and s[32] and s[56] == depth // 5
        assert end in reach(t, start)
        return t
    assert anchors[0] == 1 and t.count(7) == t.count(8) == 1
    assert t.count(10) == 2 and t[s[40]] == t[s[41]] == 10
    actors = [v for v in s[32:36] if v]
    if depth == 21:
        assert not actors
    else:
        assert 3 <= len(actors) <= 4
        if depth > 1:
            assert t.count(24) == 2 and t[anchors[2]] == t[anchors[3]] == 24
        else:
            assert t.count(24) == 0
    table = list(anchors[1:16]) + list(s[40:42]) + actors + [start, end]
    assert len(set(table)) == len(table), table
    assert all(t[x] not in (4, 5, 6, 12) for x in table), table
    if depth in (6, 11, 16, 21):
        assert t[anchors[1]] == 27 and t.count(27) == 1
    n = struct.unpack_from(">H", page, 128 + 48)[0]
    assert n <= 33
    doors = struct.unpack_from(f">{n}H", page, 128 + 64)
    keys = struct.unpack_from(f">{n}H", page, 384 + 16)
    count = Counter(t[p] for p in doors)
    assert set(count) <= {4, 5, 12}
    assert len(set(doors)) == n
    assert all(not holes[q] or t[q] == 12 for q in range(1024))
    assert t.count(12) == count[12] + holes.count(255)
    stats["doors"] += n
    stats["secrets"] += count[4]
    fuel = page[2816:3840]
    stats["locks"] += count[12] - page[2688 + 9]
    stats["bookshelves"] += fuel.count(11)
    stats["max_doors"] = max(n, stats["max_doors"])
    assert fuel.count(10) + fuel.count(11) == page[2688 + 9] == fuel.count(2)
    stats["chasms"] += bool(holes.count(255))
    raw = bytes(t)
    for p in doors:
        if t[p] == 4:
            t[p] = 5
    seen = reach(t, start)
    assert end in seen and s[40] in seen, (s, anchors)
    if depth in (6, 11, 16, 21):
        assert anchors[1] in seen
    pit = struct.unpack_from(">H", page, 384 + 0x94)[0] != 65535
    projected = page[2688 + 8]
    assert projected + page[2688 + 9] + pit == count[12]
    assert len(set(x for x in keys if x)) == count[12]
    assert sum(x in seen for x in keys if x) == projected + page[2688 + 9]
    stats["barricades"] += page[2688 + 9]
    for p, k in zip(doors, keys):
        assert bool(k) == (t[p] == 12)
        if k:
            assert (fuel[p] in (10, 11)) == (fuel[k] == 2)
            assert t[k] == 36 and k not in table
            t[p] = 5
    seen = reach(t, start)
    assert len(seen) == 1024 - t.count(4) - t.count(12)
    target = struct.unpack_from(">H", page, 384 + 0xB4)[0]
    if target != 65534:
        assert target in seen and target not in actors
        stats["pit" if pit else "fallback"] += 1
    return raw


def run(system, rom, bios, library, base, count, trace=None, sewers=None, nature=False):
    if not __debug__ or not 0 <= base < base + count <= 65536:
        raise ValueError("Invalid run")
    core = C.CDLL(str(library.resolve()))
    core.boot.argtypes = [C.c_void_p, C.c_size_t, C.c_char_p, C.c_size_t, C.c_int]
    core.step.restype = core.workram.restype = C.c_void_p
    data = bytearray(rom.read_bytes())
    chip = (bios / ("aes.zip" if system == "aes" else "neogeo.zip")).read_bytes()
    core.set_region25(0)
    assert (
        core.boot(
            (C.c_uint8 * len(data)).from_buffer(data),
            len(data),
            chip,
            len(chip),
            int(system == "mvs"),
        )
        == 1
    )
    core.board(0)
    ram = core.workram()
    start = time.monotonic()
    previous = seq = peak = 0
    stats = Counter()
    digest = hashlib.sha256()
    # Optional stream for the SEWERS207 diagnostic. Both buffers are written
    # before the serial changes, like the main double-buffered snapshot.
    extra = sewers.open("xb") if sewers else None
    out = trace.open("xb") if trace else None
    try:
        for frame in range(1500 + count * 26 * 180):
            core.step(0, 0)
            assert not core.errors25(), (seq, frame)
            magic, serial = struct.unpack(">II", C.string_at(ram + 0xAFF0, 8))
            if frame - previous > 1200:
                raise AssertionError(("stall", frame, seq, magic, serial))
            if magic != 0x4D583237 or serial == seq:
                continue
            assert serial == seq + 1
            if seq:
                peak = max(peak, frame - previous)
            previous = frame
            page = C.string_at(ram + 0xB000 + 4096 * (seq & 1), 3840)
            seed, depth = base + seq // 26, seq % 26 + 1
            try:
                raw = check(page, seed, depth, stats)
            except Exception:
                for y in range(32):
                    print(
                        "".join(
                            {4: "#", 5: "+", 12: "X", 7: "<", 8: ">"}.get(v, ".")
                            for v in page[640 + 32 * y : 672 + 32 * y]
                        )
                    )
                print("failed", seed, depth, frame, page[:128].hex(), flush=True)
                raise
            if extra:
                if depth <= 4:
                    pair = C.string_at(ram + 0xD000 + 2048 * (seq & 1), 2048)
                    assert pair[:32] == bytes([4]) * 32, (seed, depth, "sewer bank")
                    entry = struct.unpack_from(">H", page, 44)[0]
                    assert pair[entry] == pair[entry + 1024] == 7
                    extra.write(pair)
                    if nature:
                        # Initial reservation roles and final collisions.
                        extra.write(C.string_at(ram + 0xE000 + 1024 * (seq & 1), 1024))
                        extra.write(raw)
                if depth < 26 and depth % 5:
                    extra.write(page[177:178])  # low byte of numberDoors207
            digest.update(raw)
            if out:
                out.write(raw)
            seq = serial
            if seq % 1664 == 0 or seq == 26 * count:
                print(
                    system,
                    base,
                    seq,
                    frame + 1,
                    peak,
                    round(time.monotonic() - start, 2),
                    digest.hexdigest(),
                    flush=True,
                )
            if seq == 26 * count:
                print("PASS", system, base, count, seq, sorted(stats.items()), flush=True)
                return
    finally:
        if out:
            out.close()
        if extra:
            extra.close()
    raise AssertionError("Incomplete matrix")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("system", choices=("aes", "mvs"))
    for name in ("rom", "bios", "library"):
        cli.add_argument(name, type=Path)
    cli.add_argument("--base", type=int, default=0)
    cli.add_argument("--count", type=int, default=64)
    cli.add_argument("--trace", type=Path)
    cli.add_argument("--sewers", type=Path, help="write sewer and threshold evidence")
    cli.add_argument("--nature", action="store_true", help="include Patch source and output")
    args = cli.parse_args()
    if args.nature and not args.sewers:
        cli.error("--nature requires --sewers")
    run(**vars(args))
