"""Cross-check room roles, ordered doors and carried state for a seed interval."""
import argparse
import ctypes as C
import hashlib
from pathlib import Path
import struct
import subprocess
import tempfile
from check import BASE, install
from network import HERE, java

DEPTHS = tuple(d for d in range(1,25) if d%5)
HEADER = struct.Struct(">HBB4H4B")
DIGEST = "cd02ab2326026834ccacb7e36ddffaf0388a677b08c2713a96adb20b8e0f4294"


MAP_DIGEST = "a1c12496b8c66d36d63970d41e11316249a4f76859214d8fa42e5c9ee7e6d2df"
SAMPLE = "dcc6cf2c119ac7f13da29d0edb1fdc73e370ddd8ed60d68a52bacbb4eb0121d3"


GATE_DIGEST = "1a3e6e6253d6ff82353640d35be0648fc85e029ec3b402235aa3e373896e3575"
GATE_SAMPLE = "0d41e6ac864d554626b9dbfeaf73559dd7d61a9f3cef226c4d33080cbc0f59fe"


def fingerprint(start, stop, geometry, policy):
    if policy:
        return {(0,65536):GATE_DIGEST, (0,2048):GATE_SAMPLE}.get((start,stop))
    if (start,stop)==(0,65536):
        return MAP_DIGEST if geometry else DIGEST
    if (start,stop)==(0,2048) and geometry:
        return SAMPLE
    return None


def reference(archive, engine, output, start, stop, geometry=False, policy=False):
    with Path(output).open("xb") as f:
        java(archive,engine,"Atlas",[str(start),str(stop)]+(["map"] if geometry else ["policy"] if policy else []),f)
    with Path(output).open("rb") as f:
        digest=hashlib.file_digest(f,"sha256").hexdigest()
    print("Java", start, stop, digest)
    expected=fingerprint(start,stop,geometry,policy)
    if expected and digest!=expected:
        raise ValueError("Unexpected atlas reference")


def build(assembler, rom, output, start, stop, geometry=False, policy=False):
    data = bytearray(Path(rom).read_bytes())
    if hashlib.sha256(data).hexdigest() != BASE:
        raise ValueError("M201 campaign required")
    with tempfile.TemporaryDirectory() as work:
        subprocess.run([str(Path(assembler).resolve()), "-quiet", "-m68000", "-Fbin",
                        "-DNET207=1", "-DATLAS207=1", *(["-DMAP207=1"] if geometry else ["-DGATES207=1"] if policy else []),
                        f"-DSTART207={start}",
                        f"-DTOTAL207={(stop-start)*20}", "-I"+str(HERE), "-o", "atlas.bin",
                        str(HERE/"partition.s")], cwd=work, check=True)
        install(data, Path(work,"atlas.bin").read_bytes(), output)


def run(system, rom, bios, library, start, stop, trace=None, geometry=False, policy=False):
    lib = C.CDLL(str(Path(library).resolve()))
    lib.boot.argtypes = [C.c_void_p, C.c_size_t, C.c_char_p, C.c_size_t, C.c_int]
    lib.step.restype = lib.workram.restype = C.c_void_p
    data = bytearray(Path(rom).read_bytes())
    chip = Path(bios, "aes.zip" if system == "aes" else "neogeo.zip").read_bytes()
    lib.set_region25(0)
    assert lib.boot((C.c_uint8*len(data)).from_buffer(data), len(data), chip,
                    len(chip), int(system == "mvs")) == 1
    lib.board(0)
    ram=lib.workram()
    total=(stop-start)*20
    seq=pos=worst=previous=0
    checksum=hashlib.sha256()
    digest=fingerprint(start,stop,geometry,policy)
    if not trace and not digest:
        raise ValueError("Partial runs require the matching --trace")
    ref = Path(trace).open("rb") if trace else None
    try:
        for frame in range(1000+total*40):
            lib.step(0,0)
            assert not lib.errors25()
            magic,count=struct.unpack(">II",C.string_at(ram+0x7000,8))
            if frame-previous>1500:
                raise AssertionError(("Stalled",seq,frame,C.string_at(ram+0x8800,24).hex()))
            if magic!=0x41543237 or count==seq:
                continue
            assert count==seq+1,(frame,seq,count)
            page=ram+0x9000+(seq&1)*2048
            if policy:
                meta=struct.unpack(">HBBHHBB",C.string_at(page,10))
                seed,depth,m,rng,hits,k,b=meta
                chunk=C.string_at(page,14+m+2*(k+b))
            elif geometry:
                meta=struct.unpack(">3H",C.string_at(page,6))
                seed,depth,rng=meta
                chunk=C.string_at(page,1030)
            else:
                meta=HEADER.unpack(C.string_at(page,16))
                seed,depth,attempts,first,rng,rooms,links,entry,exit_,shop,weak=meta
                assert 8<=rooms<=100 and 0<links<=3*rooms-6 and 1<=attempts<=59,meta
                chunk=C.string_at(page,30+rooms*5+links*4)
            assert seed==start+seq//20 and depth==DEPTHS[seq%20],(seq,meta)
            if ref:
                expected=ref.read(len(chunk))
                if expected!=chunk:
                    i=next((k for k,p in enumerate(zip(expected,chunk)) if p[0]!=p[1]),len(expected))
                    raise AssertionError((seq,i,meta,expected[:16].hex(),
                                          chunk[i:i+15].hex(),expected[i:i+15].hex()))
            checksum.update(chunk)
            pos+=len(chunk)
            if seq:
                worst=max(worst,frame-previous)
            previous=frame
            seq=count
            if seq%10240==0 or seq==total:
                print(system,seq,frame+1,pos,worst,checksum.hexdigest(),flush=True)
            if seq==total:
                if ref:
                    assert not ref.read(1),"Trailing reference data"
                if digest:
                    assert checksum.hexdigest()==digest
                print("OK",system,start,stop,seq,"floors",frame+1,"frames",flush=True)
                return
    finally:
        if ref:
            ref.close()
    raise AssertionError(("Incomplete run",seq))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    cli=argparse.ArgumentParser(description=__doc__)
    sub=cli.add_subparsers(required=True)
    for fn,fields in [(reference,"archive engine output"),(build,"assembler rom output"),
                      (run,"system rom bios library")]:
        cmd=sub.add_parser(fn.__name__)
        cmd.set_defaults(fn=fn)
        for name in fields.split():
            cmd.add_argument(name,choices=("aes","mvs") if name=="system" else None)
        profile=cmd.add_mutually_exclusive_group()
        profile.add_argument("--policy",action="store_true",help="compare locks, secrets, drops and landings")
        profile.add_argument("--geometry",action="store_true",help="compare painted maps")
        cmd.add_argument("--start",type=int,default=0)
        cmd.add_argument("--stop",type=int,default=65536)
        if fn==run:
            cmd.add_argument("--trace",type=Path)
    opts=vars(cli.parse_args())
    if not 0<=opts["start"]<opts["stop"]<=65536:
        cli.error("Expected a non-empty interval of 16-bit seeds")
    opts.pop("fn")(**opts)
