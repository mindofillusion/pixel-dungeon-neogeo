"""Reduce Geolith logs from all 32 shards. Elapsed time is informational."""
import argparse
import ast
from collections import Counter
import hashlib
from pathlib import Path


def parse(path, system, base):
    lines = path.read_text().splitlines()
    if len(lines) != 65:
        raise ValueError(f"{path.name}: incomplete trace")
    chain = []
    for i, line in enumerate(lines[:-1], 1):
        bios, start, floors, frames, peak, _, digest = line.split()
        if (bios, int(start), int(floors)) != (system, base, i * 1664):
            raise ValueError(f"{path.name}: unexpected progress")
        if len(bytes.fromhex(digest)) != 32:
            raise ValueError(f"{path.name}: invalid digest")
        chain.append(digest)
    prefix = f"PASS {system} {base} 4096 106496 "
    if not lines[-1].startswith(prefix):
        raise ValueError(f"{path.name}: missing verdict")
    counts = dict(ast.literal_eval(lines[-1][len(prefix):]))
    return chain, counts, int(frames), int(peak)


def summarize(source):
    stats = Counter()
    frames = Counter()
    peak = Counter()
    maximum = 0
    chain = hashlib.sha256()
    print("first last aes_frames mvs_frames aes_peak mvs_peak terrain_sha256")
    for start in range(0, 65536, 4096):
        a = parse(source / f"aes-{start}.log", "aes", start)
        m = parse(source / f"mvs-{start}.log", "mvs", start)
        if a[:2] != m[:2]:
            raise ValueError(f"{start}: AES/MVS mismatch")
        for digest in a[0]:
            chain.update(bytes.fromhex(digest))
        maximum = max(maximum, a[1].pop("max_doors"))
        stats.update(a[1])
        for name, result in (("aes", a), ("mvs", m)):
            frames[name] += result[2]
            peak[name] = max(peak[name], result[3])
        print(start, start+4095, a[2], m[2], a[3], m[3], a[0][-1])
    print("sha256_of_1024_binary_digests", chain.hexdigest())
    print("max_doors", maximum)
    for k in sorted(stats):
        print(k, stats[k])
    for name in ("aes", "mvs"):
        print(name, "frames", frames[name], "peak_gap", peak[name])
    print("PASS 65536 seeds x 26 floors x 2 BIOS")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    summarize(**vars(cli.parse_args()))
