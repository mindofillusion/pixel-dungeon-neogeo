"""Volatile word width. Execute 65,536 masks × 16 positions on a Geolith CPU."""
import argparse
import ctypes as C
import hashlib
from pathlib import Path
import struct
import subprocess
import tempfile
from check import BASE, install

ASM = """
 org $80000
 movem.l d0-d7/a0-a6,-(sp)
 lea $107000,a5
 cmpi.l #$42495453,(a5)
 beq.s .next
 move.l #$42495453,(a5)
 clr.l 12(a5)
 clr.l 16(a5)
.next:
 move.l 12(a5),d4
 cmpi.l #65536,d4
 bhs.s .end
 moveq #15,d6
.mask:
 move.w d4,4(a5)
 move.w d4,d2
 not.w d2
 move.w d2,6(a5)
 moveq #15,d3
.bit:
 clr.w 8(a5)
 move.l d3,-(sp)
 bsr.w probe
 addq.l #4,sp
 moveq #0,d2
 btst d3,d4
 beq.s .compare
 move.w #610,d2
.compare:
 cmp.w 8(a5),d2
 beq.s .ok
 addq.l #1,16(a5)
.ok:
 dbra d3,.bit
 addq.l #1,d4
 dbra d6,.mask
 move.l d4,12(a5)
.end:
 movem.l (sp)+,d0-d7/a0-a6
 rts
probe: incbin "probe.bin"
"""


def build(assembler, rom, binary, output):
    data = bytearray(Path(rom).read_bytes())
    if hashlib.sha256(data).hexdigest() != BASE:
        raise ValueError("M201 campaign required")
    with tempfile.TemporaryDirectory() as work:
        Path(work, "bits.s").write_text(ASM)
        Path(work, "probe.bin").write_bytes(Path(binary).read_bytes())
        subprocess.run([str(Path(assembler).resolve()), "-quiet", "-m68000", "-Fbin",
                        "-o", "bits.bin", "bits.s"], cwd=work, check=True)
        install(data, Path(work, "bits.bin").read_bytes(), output)


def run(system, rom, bios, library, variant):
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
    for frame in range(12000):
        lib.step(0, 0)
        assert not lib.errors25()
        magic, count, errors = struct.unpack(">I8xII", C.string_at(ram, 20))
        if magic == 0x42495453 and count == 65536:
            print(system, variant, count*16, "tests", errors, "mismatches", frame+1, "frames")
            assert errors == (0 if variant == "guarded" else 1048576)
            return
    raise AssertionError("Incomplete diagnostic")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(required=True)
    for name, function, fields in [
        ("build", build, "assembler rom binary output"),
        ("run", run, "system rom bios library variant"),
    ]:
        command = sub.add_parser(name)
        command.set_defaults(function=function)
        for field in fields.split():
            command.add_argument(field, choices={"system": ("aes","mvs"),
                                                 "variant": ("guarded","control")}.get(field))
    options = vars(cli.parse_args())
    options.pop("function")(**options)
