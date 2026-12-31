"""Build a separate instrumented Geolith from the verified test-geolith.sh stage."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

COUNTERS = r"""
#include <stdio.h>
unsigned pd_video, pd_frame;
static unsigned pd_phase, pd_start, pd_sp, pd_cycles[3];
static void pd_probe(unsigned pc, unsigned sp) {
    if (pc == 0x4b6) {
        pd_phase = 1;
        pd_start = pd_frame;
        pd_sp = sp;
        pd_cycles[0] = pd_cycles[1] = pd_cycles[2] = pd_video = 0;
    }
    if (!pd_phase) return;
    if (sp < pd_sp) pd_sp = sp;
    if (pc == 0x4bc) pd_phase = 2;
    if (pc == 0x4c2) pd_phase = 3;
    if (pc == 0x4c8) {
        printf("PD_METRIC %u %u %u %u %u %u %u\n", pd_start, pd_frame,
            pd_cycles[0], pd_cycles[1], pd_cycles[2], pd_video, pd_sp);
        pd_phase = 0;
    }
}
"""


def edit(path, pairs):
    text = path.read_text()
    for before, after in pairs:
        if text.count(before) != 1:
            raise ValueError(f"{path}: unexpected Geolith source")
        text = text.replace(before, after)
    path.write_text(text)


def build(stage, output):
    core = output / "core"
    shutil.copytree(stage/"core", core, ignore=shutil.ignore_patterns("*.o", "*.so"))
    entry = "int m68k_execute(int num_cycles)"
    hook = "m68ki_instr_hook(REG_PC);"
    use = "USE_CYCLES(CYC_INSTRUCTION[REG_IR]);"
    edit(core/"src/m68k/m68kcpu.c", [
        (entry, COUNTERS+entry),
        (hook, "pd_probe(REG_PC, REG_SP);\nint pd_before = GET_CYCLES();\n"+hook),
        (use, use+"\nif (pd_phase) pd_cycles[pd_phase-1] += pd_before - GET_CYCLES();"),
    ])
    write = "geo_lspc_vram_wr(value);"
    edit(core/"src/geo_m68k.c", [(write, "extern unsigned pd_video;\n++pd_video;\n"+write)])
    edit(core/"bridge.c", [("geo_exec();", "extern unsigned pd_frame;\n++pd_frame;\ngeo_exec();")])
    subprocess.run(["make", "-s", "-j4"], cwd=core, check=True)
    return core/"bench.so"


def measure(stage, bios, rom, directory, bench, machine):
    work = directory/machine
    work.mkdir()
    for f in (stage/"input").glob("*.py"):
        shutil.copyfile(f, work/f.name)
    shutil.copyfile(bench, work/"bench.so")
    shutil.copyfile(rom, work/"demo.neo")
    env = dict(os.environ, TZ="UTC", PD_BENCH=str(work), PD_BIOS=str(bios))
    log = directory/(machine+".log")
    with log.open("x") as stream:
        subprocess.run([sys.executable, "-Bu", "balance.py", machine, "1", "0", "0"],
                       env=env, cwd=work, stdout=stream, stderr=subprocess.STDOUT, check=True)
    rows = []
    floor = 0
    phase = "BOOT"
    for line in log.read_text().splitlines():
        if line.startswith(("DESCENTE ", "TEMPLE ", "RETOUR ")):
            phase, floor = line.split()[:2]
        if line.startswith("PD_METRIC "):
            start, end, pre, rust, post, words, sp = map(int, line.split()[1:])
            if not 0x100000 <= sp <= 0x10f300 or pre*rust*post == 0:
                raise ValueError(line)
            rows.append((phase, floor, start, end-start+1, pre, rust, post,
                         pre+rust+post, words, 0x10f300-sp))
    if len(rows) < 1000 or (phase, floor) != ("RETOUR", "1"):
        raise ValueError("Missing game loop or return to floor 1")
    with (directory/(machine+".tsv")).open("x", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow("phase floor start frames pre rust post cycles words stack".split())
        writer.writerows(rows)
    print(machine, len(rows), "completed loops")
    for idx, field in [(3,"frames"), (7,"cycles"), (8,"words"), (9,"stack")]:
        values = sorted(r[idx] for r in rows)
        print(field, "median/p95/p99/max", *[values[len(values)*p//100] for p in (50,95,99)],
              values[-1])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("stage", "bios", "rom"):
        cli.add_argument(name, type=lambda s: Path(s).resolve(strict=True))
    args = cli.parse_args()
    directory = Path(tempfile.mkdtemp(prefix="metrics-", dir=args.stage))
    print(directory, hashlib.sha256(args.rom.read_bytes()).hexdigest(), flush=True)
    bench = build(args.stage, directory)
    for machine in ("aes", "mvs"):
        measure(**vars(args), directory=directory, bench=bench, machine=machine)
