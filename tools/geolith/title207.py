"""Compare both languages and all hero selection panels in two fresh Geolith boots."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

from PIL import Image, ImageChops

CAPTURE = """
exec(open("checks.py").read().split("if __name__==")[0])
for i in range(8):
    if i == 4:
        go(48, 128)
        go(12)
    assert state()[60] == i % 4 and word(0x4e6) == i // 4
    snap(str(i))
    tap(8)
assert not d.errors25()
"""


def check(bench, bios, rom, out):
    if not __debug__:
        raise ValueError("Python assertions required")
    out.mkdir()
    for system in ("aes", "mvs"):
        folders = []
        for tag, source in [("before", bench / "Pixel-Dungeon-M206.neo"), ("after", rom)]:
            folder = (out / (system + "-" + tag)).resolve()
            folders.append(folder)
            folder.mkdir()
            for f in ("checks.py", "session.py", "probe.py", "reference.py", "bench.so"):
                shutil.copyfile(bench / f, folder / f)
            shutil.copyfile(source, folder / "demo.neo")
            env = dict(os.environ, PD_BENCH=str(folder), PD_BIOS=str(bios.resolve()))
            with (folder / "capture.log").open("xb") as log:
                subprocess.run([sys.executable, "-B", "-c", CAPTURE, system],
                               cwd=folder, env=env, stdout=log, check=True, timeout=60)
        for i in range(8):
            pair = [p / f"{system}-{i}.png" for p in folders]
            with Image.open(pair[0]) as a, Image.open(pair[1]) as b:
                delta = ImageChops.difference(a, b)
                assert delta.getbbox() == (203, 60, 208, 67), (system, i, delta.getbbox())
        print("PASS", system, "8 title panels")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ("bench", "bios", "rom", "out"):
        cli.add_argument(key, type=Path)
    check(**vars(cli.parse_args()))
