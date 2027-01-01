"""Host experiment for per-cell grass cuts alongside campaign door prefixes.

Never reads or writes a game card. Input is a pair of diagnostic ROM exports.
"""
import argparse
from pathlib import Path
import re
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import door_prefix as doors

INDEX = struct.Struct(">4H")
SIZE = 156 - (8 + doors.CAPACITY) - 2
BITS = (SIZE - INDEX.size) * 8


def pack(widths, masks):
    """Floor one occupies the low bits. Number cells by initial raw position."""
    if len(widths) != 4 or len(masks) != 4 or sum(widths) > BITS:
        raise ValueError("Sewer bit budget")
    offset = value = 0
    for width, mask in zip(widths, masks):
        if width < 0 or mask < 0 or mask.bit_length() > width:
            raise ValueError("Out-of-range cut mask")
        value |= mask << offset
        offset += width
    return INDEX.pack(*widths) + value.to_bytes(SIZE - INDEX.size, "little")


def unpack(image):
    if len(image) != SIZE:
        raise ValueError("Sewer payload size")
    widths = INDEX.unpack_from(image)
    value = int.from_bytes(image[INDEX.size:], "little")
    if sum(widths) > BITS or value >> sum(widths):
        raise ValueError("Sewer length or nonzero padding")
    return widths, value


def restore(image, depth, raw):
    """Reconstruct only one floor, even before any earlier floor was loaded."""
    if not 1 <= depth <= 4 or len(raw) != 1024:
        raise ValueError("Floor")
    widths, value = unpack(image)
    if raw.count(2) != widths[depth-1]:
        raise ValueError("Regenerated width mismatch")
    value >>= sum(widths[:depth-1])
    out = bytearray(raw)
    pos = raw.find(2)
    while pos >= 0:
        if value & 1:
            out[pos] = 1
        value >>= 1
        pos = raw.find(2, pos+1)
    return bytes(out)


# Alternative without changing door storage. The former sewer plot slots
# cover bits 0..35. Floors 6..24 excluding bosses and the market keep bits
# 36..170. Bits 171..183 have no corresponding harvestable region.
KEEP = ((1 << 171) - 1) ^ ((1 << 36) - 1)
DIRECT = 133


def split_plots(old, widths, masks):
    """Return two candidate fields, without touching any card image."""
    if len(old) != 23 or any(n > 127 for n in widths) or sum(widths) > DIRECT:
        raise ValueError("Plot budget")
    _, cuts = unpack(pack(widths, masks))
    fields = sum(n << (7*d) for d, n in enumerate(widths))
    plots = int.from_bytes(old, "little") & KEEP
    plots |= fields | ((cuts & 255) << 28) | ((cuts >> 120) << 171)
    tail = (cuts >> 8) & ((1 << 112)-1)
    return plots.to_bytes(23, "little"), tail.to_bytes(14, "little")


def join_plots(plots, tail):
    if len(plots) != 23 or len(tail) != 14:
        raise ValueError("Plot field size")
    word = int.from_bytes(plots, "little")
    widths = tuple((word >> (7*d)) & 127 for d in range(4))
    cuts = ((word >> 28) & 255) | (int.from_bytes(tail, "little") << 8) | ((word >> 171) << 120)
    if sum(widths) > DIRECT or cuts >> sum(widths):
        raise ValueError("Noncanonical plot fields")
    return INDEX.pack(*widths) + cuts.to_bytes(SIZE - INDEX.size, "little")


def check(directory, count):
    if count != 65536 and not 1 <= count <= 4096:
        raise ValueError("Expected 1..4096 or all 65536")
    example = ()
    above120 = outside = maximum_width = 0
    other = bytes([0xa5])*23
    largest = peak = total = over = doorpeak = combined = 0
    record = doors.RECORD
    dense = [doors.worst(n) for n in range(30)]
    for base in range(0, count, 4096):
        size = min(count, 4096)
        data = (directory / f"aes-{base}.bin").read_bytes()
        if len(data) != record*size or data != (directory / f"mvs-{base}.bin").read_bytes():
            raise ValueError("Missing or unequal traces")
        for i in range(size):
            start = i*record
            seed = base+i
            nums = data[start+4096:start+4*4097:4097] + data[start+4*4097:start+record]
            if len(nums) != 20 or max(nums) > 29:
                raise ValueError("Threshold domain")
            block = b"".join(dense[n] for n in nums)
            door_image = doors.encode(block)
            payload = sum((min(n, 28)+3)//4 for n in nums)
            doorpeak = max(doorpeak, payload)
            raws = []
            for d in range(4):
                p = start + d*4097 + 3072
                raws.append(data[p:p+1024])
            widths = tuple(raw.count(2) for raw in raws)
            cells = sum(widths)
            total += cells
            over += cells > 112
            above120 += cells > 120
            maximum_width = max(maximum_width, *widths)
            fits = cells <= DIRECT and max(widths) <= 127
            outside += not fits
            if cells > largest:
                largest, peak, example = cells, seed, widths
            combined = max(combined, payload + (cells+7)//8)
            # Exercise each index boundary, an empty mask, and nonuniform cuts.
            full = tuple((1 << n)-1 for n in widths)
            partial = tuple((0x55 if (seed+d)&1 else 0xaa) *
                            ((1 << (8*((n+7)//8)))-1)//255 & cap
                            for d, (n, cap) in enumerate(zip(widths, full)))
            for masks in ((0,)*4, full, partial):
                test = door_image + b"\0\x0a" + pack(widths, masks)
                if len(test) != 156 or doors.decode(test[:97]) != block:
                    raise ValueError(f"{seed}: door corruption")
                image = test[-SIZE:]
                if fits:
                    plots, tail = split_plots(other, widths, masks)
                    changed = int.from_bytes(plots, "little") ^ int.from_bytes(other, "little")
                    if changed & KEEP or join_plots(plots, tail) != image:
                        raise ValueError(f"{seed}: direct model mismatch")
                for d in (4, 3, 2, 1):
                    raw = raws[d-1]
                    restored = restore(image, d, raw)
                    expected = bytearray(raw)
                    for bit, pos in enumerate(grass_positions(raw)):
                        if masks[d-1] & (1 << bit):
                            expected[pos] = 1
                    if restored != expected:
                        raise ValueError(f"Mismatch at {seed}/{d}")
    if not largest:
        raise ValueError("Missing grass coverage")
    print("campaigns", count, "floors", 4*count, "initial_high_grass", total)
    print("max_bits", largest, "seed", peak, "per_floor", *example)
    print("seeds_above_112_bits", over)
    print("max_single_floor", maximum_width, "above_120_bits", above120)
    print("unchanged_doors_budget", DIRECT, "outside", outside, "round_trips", 3*(count-outside))
    print("max_door_payload", doorpeak, "max_joint_payload_excluding_indices_and_slow", combined)
    print("fixed_grass_budget_bits", BITS, "remaining_whole_bytes", (BITS-largest)//8)
    print("PASS host model only", count*12, "single-floor restores")


def grass_positions(raw):
    return (match.start() for match in re.finditer(b"\x02", raw))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path)
    cli.add_argument("--count", type=int, default=65536)
    check(**vars(cli.parse_args()))
