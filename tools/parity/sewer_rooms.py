"""Run Watabou's six standard-room variants over the first four Atlas levels."""
import argparse
import hashlib
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import network

DIGEST = "e80e9d16975dd2ba5f227cbfaed885604ac34817b869356fc579f50bc8d0db73"


def compare(archive, engine, trace=None, live=None, count=65536):
    if live:
        if not 1 <= count <= 65536 or trace:
            raise ValueError("Expected 1..65536 seeds without --trace")
        report = network.java(archive, engine, "SewerRooms", [str(count), str(live.resolve())])
        print(report.decode().strip())
        return
    if count != 65536:
        raise ValueError("--count only applies to --live")
    with (trace.open("x+b") if trace else tempfile.TemporaryFile()) as output:
        network.java(archive, engine, "SewerRooms", ["65536"], output)
        output.seek(0)
        actual = hashlib.file_digest(output, "sha256").hexdigest()
    if actual != DIGEST:
        raise ValueError(f"Sewer room projection changed: {actual}")
    print("PASS 262144 Java sewer floors", actual)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive", type=Path)
    cli.add_argument("engine", type=Path)
    cli.add_argument("--trace", type=Path, help="keep the variable-size binary projection")
    cli.add_argument("--live", type=Path, help="check the two integrated painters against a Geolith run")
    cli.add_argument("--count", type=int, default=65536)
    compare(**vars(cli.parse_args()))
