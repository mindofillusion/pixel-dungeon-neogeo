"""Cross-check Watabou room splitting and neighbors, independently of campaign maps."""
import argparse
import ctypes as C
import hashlib
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from check import BASE, install

HERE = Path(__file__).resolve().parent
DIGEST = "416e1e3f9a94d76f523faa9ae19e6a17e48e42fd074f95fdc0caa4b117d54ab8"
HEADER = struct.Struct(">5H")
CASES = 2*65536


def reference(archive, output):
    sys.path.insert(0, str(HERE.parent))
    from oracle import fixture
    source = fixture(archive, "Partition.java.in")
    with tempfile.TemporaryDirectory() as work:
        Path(work, "Partition.java").write_text(source)
        subprocess.run(["javac", "-proc:none", "-encoding", "UTF-8", "-classpath", ".",
                        "Partition.java"], cwd=work, check=True)
        data = subprocess.check_output(["java", "-Xmx256m", "-cp", ".", "Partition"], cwd=work)
    assert hashlib.sha256(data).hexdigest() == DIGEST
    with Path(output).open("xb") as f:
        f.write(data)
    print("Java", CASES, "partitions", len(data), "bytes", DIGEST)


def stats(trace):
    data = Path(trace).read_bytes()
    assert hashlib.sha256(data).hexdigest() == DIGEST
    pos = 0
    for profile in (7, 6):
        sizes = []
        edges = []
        disconnected = 0
        for expected in range(65536):
            minimum, seed, rng, count, links = HEADER.unpack_from(data, pos)
            assert minimum == profile and seed == expected and 8 <= count <= 100
            assert links <= 3*count-6
            pos += HEADER.size
            area = 0
            for _ in range(count):
                x, y, u, v = data[pos:pos+4]
                assert 0 <= x < u <= 31 and 0 <= y < v <= 31
                assert u-x >= 3 and v-y >= 3
                area += (u-x)*(v-y)
                pos += 4
            assert area == 31*31
            neighbors = [[] for _ in range(count)]
            for _ in range(links):
                a, b = data[pos:pos+2]
                assert a < b < count and b not in neighbors[a]
                neighbors[a].append(b)
                neighbors[b].append(a)
                pos += 2
            visited = {0}
            todo = [0]
            for a in todo:
                for b in neighbors[a]:
                    if b not in visited:
                        visited.add(b)
                        todo.append(b)
            disconnected += len(visited) != count
            sizes.append(count)
            edges.append(links)
        print(profile, "rooms min/mean/max", min(sizes), sum(sizes)/65536, max(sizes),
              "edges", min(edges), sum(edges)/65536, max(edges),
              "disconnected", disconnected)
    assert pos == len(data)


def build(assembler, rom, output):
    data = bytearray(Path(rom).read_bytes())
    if hashlib.sha256(data).hexdigest() != BASE:
        raise ValueError("M201 campaign required")
    with tempfile.TemporaryDirectory() as work:
        subprocess.run([str(Path(assembler).resolve()), "-quiet", "-m68000", "-Fbin",
                        "-o", "partition.bin", str(HERE/"partition.s")], cwd=work, check=True)
        install(data, Path(work, "partition.bin").read_bytes(), output)


def run(system, rom, bios, library, trace=None):
    return compare(system, rom, bios, library, trace, HEADER, DIGEST, "partitions and adjacency lists")


def compare(system, rom, bios, library, trace, header, digest, what):
    ref = None
    if trace:
        ref = Path(trace).read_bytes()
        assert hashlib.sha256(ref).hexdigest() == digest
    lib = C.CDLL(str(Path(library).resolve()))
    lib.boot.argtypes = [C.c_void_p, C.c_size_t, C.c_char_p, C.c_size_t, C.c_int]
    lib.step.restype = lib.workram.restype = C.c_void_p
    data = bytearray(Path(rom).read_bytes())
    chip = Path(bios, "aes.zip" if system == "aes" else "neogeo.zip").read_bytes()
    lib.set_region25(0)
    assert lib.boot((C.c_uint8*len(data)).from_buffer(data), len(data), chip,
                    len(chip), int(system == "mvs")) == 1
    lib.board(0)
    ram = lib.workram()+0x7000
    seq = pos = 0
    checksum = hashlib.sha256()
    for frame in range(900+CASES*24):
        lib.step(0, 0)
        assert not lib.errors25()
        magic, count = struct.unpack(">II", C.string_at(ram, 8))
        if magic != 0x42535037 or count == seq:
            continue
        assert count == seq+1, (frame, seq, count)
        page = ram+16+(seq & 1)*0x500
        meta = header.unpack(C.string_at(page, header.size))
        minimum, seed, rng, rooms, links = meta[:5]
        assert minimum == 7-seq//65536 and seed == seq%65536, (seq, frame, meta)
        assert 8 <= rooms <= 100 and links <= 3*rooms-6, meta
        chunk = C.string_at(page, header.size+4*rooms+2*links)
        if ref is not None:
            expected = ref[pos:pos+len(chunk)]
            if chunk != expected:
                first = next(i for i, pair in enumerate(zip(chunk, expected)) if pair[0]!=pair[1])
                raise AssertionError((seq, first, meta, header.unpack_from(expected),
                                      chunk[first:first+8].hex(), expected[first:first+8].hex()))
        checksum.update(chunk)
        pos += len(chunk)
        seq = count
        if seq%8192 == 0:
            print(system, seq, frame+1, pos, checksum.hexdigest(), flush=True)
        if seq == CASES:
            assert checksum.hexdigest() == digest
            print("OK", system, seq, what, frame+1, "frames")
            return
    raise AssertionError(("Incomplete run", seq))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(required=True)
    for function, fields in [
        (reference, "archive output"), (stats, "trace"),
        (build, "assembler rom output"), (run, "system rom bios library"),
    ]:
        command = sub.add_parser(function.__name__)
        command.set_defaults(function=function)
        for field in fields.split():
            command.add_argument(field, choices=("aes","mvs") if field=="system" else None)
        if function == run:
            command.add_argument("--trace", type=Path)
    options = vars(cli.parse_args())
    options.pop("function")(**options)
