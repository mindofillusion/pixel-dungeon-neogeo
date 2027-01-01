"""Differential tests for room connections. See Network.md for deterministic conventions."""
import argparse
import hashlib
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ENGINE = "c0b690a4163020963e70a58a7d4f27965dc8f134"
SOURCES = {
    "Graph.java": "9ff9bd0416e06615be73984349f73702cfabda88b7462582d25727fa03ae569d",
    "Random.java": "4851f602c07806a665c4e41a9c1e9cad31175ec11d83707878e6bcc32cc31780",
    "Rect.java": "625eb12bfc4e8f9127bc317682046e4ea8f7ff23cb3b34a89437812334ecbf1b",
}
HEADER = struct.Struct(">6H4B")
CASES = 2*65536
DIGEST = "ae6bf6a52becf8757adffd2786fbd2e8598cb36e66e702205e53034113beac6f"


def java(archive, engine, program="Network", options=(), output=None):
    sys.path.insert(0, str(HERE.parent))
    from oracle import fixture
    source = fixture(archive, "Network.java.in").replace("Math.random()", "Network.draw()")
    observe = "connected.put( room, null );"
    if source.count(observe) != 1:
        raise ValueError("Unexpected Room.connect")
    source = source.replace(observe, observe+" Network.edges.write(id); Network.edges.write(room.id);")
    if program in ("Atlas", "SewerRooms"):
        source += fixture(archive, "Atlas.java.in") + fixture(archive, "Access.java.in")
    if program == "SewerRooms":
        source = source.replace("class Point {", """class Point {
            Point(){this(0,0);}
            Point(Point from){this(from.x,from.y);}
            void set(int a,int b){x=a;y=b;}
            Point offset(Point d){x+=d.x;y+=d.y;return this;}""")
        rooms = fixture(archive, "SewerRooms.java.in")
        for code, name in enumerate(("Graveyard", "Burned", "Striped", "Study", "Bridge", "Fissure"), 1):
            # Record actual dispatch without adding any random draws.
            call = f"paint{name}( level, room );"
            if rooms.count(call) != 1:
                raise ValueError(f"Unexpected painter call: {name}")
            rooms = rooms.replace(call, f"variant={code}; " + call)
        source += rooms
    with tempfile.TemporaryDirectory() as work:
        for name, digest in SOURCES.items():
            raw = (Path(engine)/"com/watabou/utils"/name).read_bytes()
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f"{name}: require watabou/PD-classes at {ENGINE} with LF endings")
            Path(work, name).write_bytes(raw.replace(b"Math.random()", b"Network.draw()"))
        Path(work, "Network.java").write_text(source, encoding="utf-8")
        subprocess.run(["javac", "-proc:none", "-encoding", "UTF-8", "-classpath", ".",
                        "-d", ".", *SOURCES, "Network.java"], cwd=work, check=True)
        cmd = ["java", "-Xmx256m", "-cp", ".", "com.watabou.utils."+program, *options]
        if output is not None:
            subprocess.run(cmd, stdout=output, cwd=work, check=True)
            return
        return subprocess.check_output(cmd, cwd=work)


def reference(archive, engine, output):
    data = java(archive, engine)
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Unexpected network trace")
    print("Java", CASES, "networks", len(data), "bytes", hashlib.sha256(data).hexdigest())
    with Path(output).open("xb") as f:
        f.write(data)


def build(assembler, rom, output):
    from check import BASE, install
    data = bytearray(Path(rom).read_bytes())
    if hashlib.sha256(data).hexdigest() != BASE:
        raise ValueError("M201 campaign required")
    with tempfile.TemporaryDirectory() as work:
        subprocess.run([str(Path(assembler).resolve()), "-quiet", "-m68000", "-Fbin",
                        "-DNET207=1", "-I"+str(HERE), "-o", "net.bin",
                        str(HERE/"partition.s")], cwd=work, check=True)
        install(data, Path(work,"net.bin").read_bytes(), output)


def run(system, rom, bios, library, trace=None):
    from partition import compare
    compare(system, rom, bios, library, trace, HEADER, DIGEST, "networks")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(required=True)
    for function, fields in [
        (reference, "archive engine output"), (build, "assembler rom output"),
        (run, "system rom bios library")
    ]:
        command = sub.add_parser(function.__name__)
        command.set_defaults(function=function)
        for field in fields.split():
            command.add_argument(field, choices=("aes","mvs") if field=="system" else None)
        if function == run:
            command.add_argument("--trace", type=Path)
    opts=vars(cli.parse_args())
    opts.pop("function")(**opts)
