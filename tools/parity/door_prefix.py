"""Host-only upper bound for trimming PD68 door suffixes, never a card writer."""
import argparse
from pathlib import Path

RECORD = 4 * 4096 + 20
CAPACITY = 89


def encode(block):
    if len(block) != 140:
        raise ValueError("Expected twenty seven-byte records")
    index = 0
    data = bytearray()
    for pos in range(0, 140, 7):
        row = block[pos:pos + 7].rstrip(b"\0")
        index = (index << 3) | len(row)
        data.extend(row)
    if len(data) > CAPACITY:
        raise ValueError("Door prefix overflow")
    return (index << 4).to_bytes(8, "big") + data.ljust(CAPACITY, b"\0")


def decode(buffer):
    if len(buffer) != 8 + CAPACITY or buffer[7] & 15:
        raise ValueError("Size or index padding")
    index = int.from_bytes(buffer[:8], "big")
    block = bytearray()
    p = 8
    for bit in range(61, 3, -3):
        length = (index >> bit) & 7
        if p + length > len(buffer) or (length and not buffer[p + length - 1]):
            raise ValueError("Overflow or redundant zero")
        block.extend(buffer[p:p + length].ljust(7, b"\0"))
        p += length
    if any(buffer[p:]):
        raise ValueError("Nonzero trailer")
    return bytes(block)


def worst(n):
    if not 0 <= n <= 29:
        raise ValueError("Unexpected door count")
    # Keep both bits of threshold 29 in the existing floor flags. We do not
    # reclaim the other flag bits. Set all representable pairs, even if an
    # individual gate would not normally have both of its bits set at once.
    return ((1 << (2 * min(28, n))) - 1).to_bytes(7, "little")


def check(directory, count):
    if not 1 <= count <= 4096 and count != 65536:
        raise ValueError("Expected 1..4096 or all 65536")
    maximum = pairs = 0
    overflow = []
    layouts = 0
    patterns = [worst(n) for n in range(30)]
    for base in range(0, count, 4096):
        size = min(count, 4096)
        a, b = [directory / f"{system}-{base}.bin" for system in ("aes", "mvs")]
        data = a.read_bytes()
        if len(data) != RECORD * size or data != b.read_bytes():
            raise ValueError(f"{base}: inconsistent diagnostic export")
        for i in range(size):
            start = i * RECORD
            seed = base + i
            doors = data[start + 4096:start + 4*4097:4097] + data[start + 4*4097:start + RECORD]
            if len(doors) != 20 or max(doors) > 29:
                raise ValueError(f"{seed}: inconsistent number of thresholds")
            for j, n in enumerate(doors):
                if n == 29:
                    overflow.append((seed, 1 + j + j//4))
            layouts += sum(doors)
            block = b"".join(patterns[n] for n in doors)
            if decode(encode(block)) != block:
                raise ValueError(f"{seed}: round trip failed")
            total = sum((min(n, 28)+3)//4 for n in doors)
            if total > maximum:
                maximum, witness = total, seed
            used = sum(min(n, 28) for n in doors)
            if used > pairs:
                pairs, dense = used, seed
    print("campaigns", count, "thresholds", layouts)
    print("maximum_payload_bytes", maximum, "first_seed", witness)
    print("maximum_inline_pairs", pairs, "first_seed", dense)
    print("threshold29", *overflow)
    print("remaining_if_89_reserved", 156 - 8 - CAPACITY - 2)
    print("remaining_at_observed_bound", 156 - 8 - maximum - 2)
    print("PASS host model only")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path)
    cli.add_argument("--count", type=int, default=65536)
    check(**vars(cli.parse_args()))
