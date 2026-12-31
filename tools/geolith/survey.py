"""Matched Geolith campaigns. Use a fresh results directory on each run."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

# Two boundaries, shortcut and all-links witnesses, regression seeds and
# distributed 16-bit samples. This is a fixed panel, not a random sample.
SEEDS = (1, 0, 65535, 53584, 641, 36402, 2, 3, 4, 8191, 16384, 25013,
         32768, 40961, 49152, 57343)
FIELDS = ("index", "bios", "seed", "class", "hard", "exit", "phase", "floor",
          "hp", "gold", "potions", "frames", "seconds")
POINT = re.compile(r"^(DESCENTE|TEMPLE|RETOUR) (\d+) pos \d+ hp (\d+) or (\d+) "
                   r"potions (\d+) cles \d+ amulette \d+ frames (\d+)", re.M)


def panel():
    for i, seed in enumerate(SEEDS):
        for job in range(4):
            for hard in (0, 1):
                yield ("aes" if (i+job+hard)%2==0 else "mvs", seed, job, hard)


def survey(bench, bios, rom, output, lock, start, stop, careful=False, plate=False, leather=False):
    output.mkdir()
    work = output / "game"
    work.mkdir()
    for f in bench.iterdir():
        if f.is_file() and f.suffix not in (".neo", ".zip"):
            shutil.copyfile(f, work / f.name)
    shutil.copyfile(rom, work / "demo.neo")
    if plate or leather:
        shutil.copyfile(Path(__file__).with_name("plate.py"), work / "plate.py")
    digest = hashlib.sha256(rom.read_bytes()).hexdigest()
    (output / "ROM.sha256").write_text(digest+"  game/demo.neo\n")
    policy = "leather" if leather else "plate" if plate else "careful" if careful else "direct"
    (output / "policy.txt").write_text(policy+"\n")
    env = dict(os.environ, PD_BIOS=str(bios.resolve()), PD_BENCH=str(work.resolve()),
               TZ="UTC", PYTHONDONTWRITEBYTECODE="1")
    failures = 0
    with (output / "campaigns.tsv").open("x", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(FIELDS)
        for i, case in enumerate(panel()):
            if not start <= i < stop:
                continue
            if (output / "stop").exists():
                break
            script = "plate.py" if plate or leather else "balance.py"
            cmd = [sys.executable, "-Bu", script, *map(str, case)]
            if leather:
                cmd.append("--leather")
            if careful:
                cmd.append("careful")
            if lock:
                cmd = ["flock", str(lock.resolve()), *cmd]
            t = time.monotonic()
            log = output / f"{i:03}.log"
            with log.open("xb") as f:
                result = subprocess.run(cmd, cwd=work, env=env, stdout=f,
                                        stderr=subprocess.STDOUT)
            text = log.read_text(errors="replace")
            records = POINT.findall(text)
            code = result.returncode
            route = ([("DESCENTE", i) for i in range(1, 26)] + [("TEMPLE", 26)]
                     + [("RETOUR", i) for i in range(26, 0, -1)])
            if not code and ("OK scenario" not in text or
                             [(r[0], int(r[1])) for r in records] != route):
                code = 99
            failures += int(code != 0)
            last = records[-1] if records else ("-",)*6
            row = (i, *case, code, *last, round(time.monotonic()-t, 2))
            writer.writerow(row)
            stream.flush()
            print(*row, flush=True)
            if not records and code:
                raise SystemExit(f"No descent started, inspect {log}")
    print("Non-completions:", failures)
    return int(bool(failures))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("bench", "bios", "rom", "output"):
        cli.add_argument(name, type=Path)
    cli.add_argument("--lock", type=Path)
    choice = cli.add_mutually_exclusive_group()
    choice.add_argument("--careful", action="store_true", help="search twice near entrances")
    choice.add_argument("--plate", action="store_true", help="M206 only, equip plate on floor 2")
    choice.add_argument("--leather", action="store_true", help="M206 only, equip leather on floor 2")
    cli.add_argument("--start", type=int, default=0)
    cli.add_argument("--stop", type=int, default=128)
    args = cli.parse_args()
    if not 0 <= args.start < args.stop <= 128:
        cli.error("Expected a non-empty interval in [0, 128)")
    sys.exit(survey(**vars(args)))
