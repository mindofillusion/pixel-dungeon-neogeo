"""Size a hypothetical door/item extension. No campaign or card data is touched."""
import hashlib
from pathlib import Path
import struct
import sys

from atlas import DEPTHS, GATE_DIGEST

HEADER = struct.Struct(">HBBHHBB")
RESERVE = 156
# Indexed by the ordered links of the regenerated policy. 0 = unchanged.
# 5: closed/open/destroyed. 6,9: hidden or locked/closed/open/destroyed.
# 10,11: intact/destroyed. One extra pickup bit per lock (including the pit)
# and per barricade. No carried inventory, item positions or actors here.
WIDTH = {1: 0, 5: 2, 6: 2, 9: 2, 10: 1, 11: 1, 12: 0, 13: 0}


def layout(doors):
    pickups = sum(doors.count(kind) for kind in (9, 10, 11))
    return [WIDTH[v] for v in doors if WIDTH[v]] + [1] * pickups


def pack(widths, fields, size):
    value = 0
    bits = 0
    for width, field in zip(widths, fields, strict=True):
        if not 0 <= field < 1 << width:
            raise ValueError("Invalid field")
        value = (value << width) | field
        bits += width
    if bits > size * 8:
        raise ValueError("Slot overflow")
    return (value << (size * 8 - bits)).to_bytes(size, "big")


def unpack(widths, data, size):
    if len(data) != size:
        raise ValueError("Wrong length")
    value = int.from_bytes(data, "big")
    available = size * 8
    fields = []
    for width in widths:
        available -= width
        if available < 0:
            raise ValueError("Slot overflow")
        fields.append((value >> available) & ((1 << width) - 1))
    if value & ((1 << available) - 1):
        raise ValueError("Nonzero padding")
    return fields


def indexed(plan, capacity):
    # One nibble per floor, in visit order. Unvisited suffix has zero lengths.
    sizes = [0] * len(DEPTHS)
    body = bytearray()
    for i, d in enumerate(DEPTHS):
        if d in plan:
            widths, fields = plan[d]
            sizes[i] = (sum(widths) + 7) // 8
            body.extend(pack(widths, fields, sizes[i]))
    data = pack([4] * len(sizes), sizes, 10) + body
    if len(data) > capacity:
        raise ValueError("Body overflow")
    return data.ljust(capacity, b"\0")


def offsets(data):
    sizes = unpack([4] * len(DEPTHS), data[:10], 10)
    pos = 10
    result = {}
    for d, n in zip(DEPTHS, sizes):
        if n > 8 or pos + n > len(data):
            raise ValueError("Index overflow")
        result[d] = pos, n
        pos += n
    if any(data[pos:]):
        raise ValueError("Nonzero trailer")
    return result


def records(f):
    for seed in range(65536):
        for depth in DEPTHS:
            s, d, n, _, _, keys, fire = HEADER.unpack(f.read(HEADER.size))
            if (s, d) != (seed, depth):
                raise ValueError("Wrong record order")
            links = f.read(n)
            if links.count(9) - keys not in (0, 1) or links.count(10) + links.count(11) != fire:
                raise ValueError("Wrong access item count")
            f.read(4 + 2 * (keys + fire))
            yield seed, depth, layout(links)
    if f.read(1):
        raise ValueError("Trailing input")


def audit(path):
    maxima = {d: (0, 0) for d in DEPTHS}
    peak = aligned = (0, 0)
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != GATE_DIGEST:
            raise ValueError("Verified policy.bin required")
        f.seek(0)
        for s, d, widths in records(f):
            if d == 1:
                bits = padded = 0
            n = sum(widths)
            bits += n
            padded += (n + 7) // 8
            if n > maxima[d][0]:
                maxima[d] = n, s
            if d == 24:
                if bits > peak[0]:
                    peak = bits, s
                if padded > aligned[0]:
                    aligned = padded, s
    print("depth\toffset\tbytes\tmax_bits\tfirst_seed")
    total = 0
    slots = {}
    for d, (bits, seed) in maxima.items():
        size = (bits + 7) // 8
        slots[d] = total, size
        print(d, total, size, bits, seed, sep="\t")
        total += size
    print("packed_bits", *peak, "floor_aligned_bytes", *aligned)
    print("fixed_bytes", total, "remaining", RESERVE - total)
    if total > RESERVE:
        raise ValueError("Exceeds M6 reserve")
    capacity = 10 + aligned[0]
    print("indexed_bytes", capacity, "remaining", RESERVE - capacity)
    # Check both packed images in reverse order so a
    # shifted boundary cannot silently corrupt the previous or following slot.
    with path.open("rb") as f:
        for s, d, widths in records(f):
            if d == 1:
                image = bytearray(total)
                plan = {}
            off, size = slots[d]
            fields = [(s + d + i) % (1 << w) for i, w in enumerate(widths)]
            plan[d] = widths, fields
            image[off:off+size] = pack(widths, fields, size)
            if d == 24:
                variable = indexed(plan, capacity)
                index = offsets(variable)
                for k in reversed(DEPTHS):
                    off, size = slots[k]
                    spec, expected = plan[k]
                    if unpack(spec, image[off:off+size], size) != expected:
                        raise ValueError((s, k))
                    off, size = index[k]
                    if unpack(spec, variable[off:off+size], size) != expected:
                        raise ValueError(("indexed", s, k))
    print("OK", 65536, "campaigns", 65536 * len(DEPTHS), "records")


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
