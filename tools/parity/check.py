"""Build a disposable 68000 fixture, then compare its output with Watabou."""
import argparse
import ctypes as C
import hashlib
from pathlib import Path
import struct
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE = "f58cbe11c4e69ba5e1bca701aac33cebc1c00455337a8112801d1035b692e952"
NAMES = ("xp", "trap_min", "poison", "clock", "hit", "ray", "dr")


def vectors():
    for line in (HERE.parent / "watabou.tsv").read_text().splitlines()[1:]:
        rule, args, expected = line.split("\t")
        inputs = list(map(int, args.split(",")))
        data = struct.pack(">4h", NAMES.index(rule), *inputs, *([0]*(3-len(inputs))))
        if rule == "ray":
            impact, trace = expected.split("/")
            points = list(map(int, trace.split(",")))
            values = [int(impact), len(points), *points]
        elif rule == "poison":
            ticks, particles = expected.split("/")
            assert particles == "3"  # graphical check is in regression201
            ticks = list(map(int, ticks.split(",")))
            values = [len(ticks), *ticks]
        elif rule == "clock":
            values = [round(float(x)*256) for x in expected.split(",")]
        else:
            values = [int(expected)]
        yield line, data, tuple(values)


def swap(data):
    out = bytearray(len(data))
    out[::2], out[1::2] = data[1::2], data[::2]
    return out


def build(assembler, rom, output):
    data = bytearray(Path(rom).read_bytes())
    if hashlib.sha256(data).hexdigest() != BASE:
        raise SystemExit("Use the original M201 campaign cartridge")
    with tempfile.TemporaryDirectory() as work:
        Path(work, "inputs.bin").write_bytes(b"".join(v[1] for v in vectors()))
        subprocess.run([str(Path(assembler).resolve()), "-quiet", "-m68000", "-Fbin",
                        "-I"+str(HERE.parents[1] / "Sources"), "-o", "fixture.bin",
                        str(HERE / "fixture.s")], cwd=work, check=True)
        code = Path(work, "fixture.bin").read_bytes()
    install(data, code, output)


def install(data, code, output):
    # Redirect the engine step entry only in a private copy. No BIOS changes.
    step = 4096 + 0x30004
    assert swap(data[step:step+2]) == b"\x60\x00"
    target = step + 2 + struct.unpack(">h", swap(data[step+2:step+4]))[0]
    assert step + 8 <= target < step + 65536
    data[target:target+6] = swap(struct.pack(">HI", 0x4ef9, 0x80000))
    assert 0 < len(code) < 0x80000 and not len(code)%2
    data[4096+0x80000:4096+0x80000+len(code)] = swap(code)
    with Path(output).open("xb") as f:
        f.write(data)
    print("Fixture", hashlib.sha256(data).hexdigest(), len(code), "bytes")


def run(system, rom, bios, library):
    lib = C.CDLL(str(Path(library).resolve()))
    lib.boot.argtypes = [C.c_void_p, C.c_size_t, C.c_char_p, C.c_size_t, C.c_int]
    lib.step.restype = lib.workram.restype = C.c_void_p
    data = bytearray(Path(rom).read_bytes())
    chip = Path(bios, "aes.zip" if system == "aes" else "neogeo.zip").read_bytes()
    lib.set_region25(0)
    assert lib.boot((C.c_uint8*len(data)).from_buffer(data), len(data), chip,
                    len(chip), int(system == "mvs")) == 1
    lib.board(0)
    ram = lib.workram() + 0x7000
    cases = list(vectors())
    seq = 0
    for frame in range(900+len(cases)*3):
        lib.step(0, 0)
        assert not lib.errors25(), (frame, lib.errors25())
        magic, counter = struct.unpack(">IH", C.string_at(ram, 6))
        if magic != 0x50443232 or counter == seq:
            continue
        assert counter == seq+1, (frame, seq, counter)
        line, _, values = cases[seq]
        got = struct.unpack(f">{len(values)}H", C.string_at(ram+16, len(values)*2))
        assert values == got, (seq, line, values, got)
        seq += 1
        if seq == len(cases):
            print(system, "OK", seq, "vectors", frame+1, "frames")
            return
    raise SystemExit(f"Timeout at {seq}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    for name, function, fields in [
        ("build", build, "assembler rom output"),
        ("run", run, "system rom bios library"),
    ]:
        command = commands.add_parser(name)
        command.set_defaults(function=function)
        for field in fields.split():
            command.add_argument(field, choices=("aes", "mvs") if field=="system" else None)
    options = vars(parser.parse_args())
    options.pop("function")(**options)
