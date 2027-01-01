"""Campaign M207 controller routes. One independent Geolith process per boot."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from threading import Lock

FILES = "attract184.py checks.py session.py probe.py reference.py compact203.py lire_carte.py bench.so 05-Goo.mcr".split()
DRIVER = Path(__file__).with_name("route207.py").resolve()


def scenarios(mode):
    if mode == "migration":
        # Play on the verified 6/7 ROM. Reload and save each depth on
        # 6/8, then launch 6/7 again to check the resulting card.
        for seed in range(1, 17):
            for system in ("aes", "mvs"):
                commands = [f"{seed%4} classic migration cards seed {seed}"]
                for label in [*map(str, range(1, 26)), "amulet"]:
                    commands += [f"0 migration restart {label}", f"0 classic migration restart {label}"]
                yield system, f"migration{seed}", commands
        return
    if mode == "gardens":
        # Complete expeditions, one per 512-seed interval on each BIOS.
        # Save after the RAM check at all five M62 garden exits.
        for i in range(128):
            seed = 512*i + ((131*i + 7) % 512)
            # The warrior on 13653 runs out of healing at depth 19.
            # Keep this seed and take the huntress through all five gardens.
            hero = 3 if seed == 13653 else (i + i//4) % 4
            for system in ("aes", "mvs"):
                yield system, f"gardens{seed}", [
                    f"{hero} gardens seed {seed}",
                    *[f"0 restart garden{floor}" for floor in (3, 8, 13, 18, 23)],
                ]
        return
    if mode == "sample":
        # Four seeds per high byte, one in each 64-seed interval.
        # The low six bits run through all values every 64 cases.
        for i in range(1024):
            seed = 64*i + ((55*i + 1) % 64)
            hero = (i + i//4) % 4
            for system in ("aes", "mvs"):
                yield system, f"sewer{seed}", [
                    f"{hero} sewer seed {seed}",
                    *[f"0 restart sewer{floor}" for floor in range(1, 5)],
                ]
        return
    for system in ("aes", "mvs"):
        if mode == "sewer":
            # Room painter witnesses, weak floors, first-attempt and
            # high-numbered seeds. Every saved position is cold-booted.
            for seed in (1, 2, 7, 11, 18, 65, 148, 177, 308, 596, 5920,
                         7469, 10777, 16081, 16147, 23038, 28989, 43893, 47003, 65535):
                yield system, f"sewer{seed}", [
                    f"{2 if seed == 10777 else seed%4} sewer seed {seed}",
                    *[f"0 restart sewer{floor}" for floor in range(1, 5)],
                ]
            continue
        if mode == "boundary":
            # All eight occurrences of 29 stored thresholds in the Java projection.
            for seed, level in (
                (4249, 24),
                (9344, 24),
                (13550, 23),
                (19045, 22),
                (38583, 24),
                (44078, 23),
                (44752, 23),
                (49847, 23),
            ):
                yield system, f"gate{seed}", [
                    f"0 boundary seed {seed} {level}",
                    "0 restart gate",
                ]
            continue
        pins = "" if system == "aes" else "ram"
        yield system, "legacy", ["0 old"]
        yield system, "storage", [f"0 {pins} storage"]
        yield system, "previous", ["0 previous write", "0 previous"]
        yield system, "pit", [f"0 {pins} fall 18"]
        yield system, "access", [f"0 {pins} access seed 11"]
        if mode == "quick":
            continue
        yield system, "attract", [f"0 {pins} attract"]
        yield system, "books", [f"0 {pins} access seed 17"]
        yield system, "fallback", [f"1 {pins} fall 65"]
        yield system, "landing", ["0 cards fall 18", "0 restart fall"]
        yield system, "other", ["2 ram storage" if not pins else "2 storage"]
        for hero, seed in enumerate((1, 2, 0, 65535)):
            args = [f"{hero} {'cards' if hero == 0 else 'ram'} seed {seed}"]
            if hero == 0:
                args += [
                    "0 restart " + label for label in "begin 1 5 11 19 24 25 amulet".split()
                ]
            yield system, "class" + str(hero), args
        if mode == "survey":
            for seed in range(3, 35):
                yield system, f"seed{seed}", [f"{seed%4} ram seed {seed}"]


def run(bench, bios, rom, out, mode="full", jobs=1):
    if not __debug__ or not 1 <= jobs <= 12:
        raise ValueError("Check Python optimization and job count")
    out.mkdir()
    print("ROM", hashlib.sha256(rom.read_bytes()).hexdigest(), flush=True)

    # Unbuffered print may issue a write for each field. Serialize the
    # whole line so concurrent BIOS jobs cannot corrupt the test report.
    report_lock = Lock()

    def report(*fields):
        with report_lock:
            print(*fields, flush=True)

    def visit(case):
        system, label, commands = case
        folder = (out / (system + "-" + label)).resolve()
        folder.mkdir()
        for f in FILES:
            shutil.copyfile(bench / f, folder / f)
        env = dict(os.environ, PD_BENCH=str(folder), PD_BIOS=str(bios.resolve()))
        start = time.monotonic()
        frames = 0
        for num, cmd in enumerate(commands):
            source = bench / "Pixel-Dungeon-M206.neo" if "write" in cmd else rom
            if "classic" in cmd.split():
                source = bench / "Pixel-Dungeon-M207-Campaign.neo"
            shutil.copyfile(source, folder / "demo.neo")
            log = folder / f"{num}.log"
            with log.open("xb") as file:
                proc = subprocess.run(
                    [sys.executable, "-IBu", str(DRIVER), system, *cmd.split()],
                    env=env,
                    cwd=folder,
                    stdout=file,
                    stderr=subprocess.STDOUT,
                    timeout=1200,
                )
            last = log.read_text().splitlines()[-1]
            if (
                proc.returncode
                or not last.startswith("PASS ")
                or last.split()[-1] != hashlib.sha256(source.read_bytes()).hexdigest()
            ):
                report("FAIL", folder.name, num, last)
                return 0
            frames += int(last.split()[-2])
        for f in FILES + ["demo.neo"]:
            (folder / f).unlink()
        report(
            "PASS",
            folder.name,
            len(commands),
            frames,
            round(time.monotonic() - start, 2),
        )
        return len(commands)

    with ThreadPoolExecutor(jobs) as pool:
        results = list(pool.map(visit, scenarios(mode)))
    if not all(results):
        raise SystemExit(f"{results.count(0)} failed")
    print("OK", mode, len(results), "cases", sum(results), "boots", flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("bench", "bios", "rom", "out"):
        cli.add_argument(name, type=Path)
    cli.add_argument("--jobs", type=int, default=1)
    cli.add_argument("--mode", choices=("quick", "full", "survey", "boundary", "sewer", "sample", "gardens", "migration"), default="full")
    run(**vars(cli.parse_args()))
