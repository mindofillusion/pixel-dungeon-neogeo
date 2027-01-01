"""Visual and bidirectional card compatibility checks against M207-Campaign."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def on_console(rom_is_new, phase):
    # Reuse the controller driver without executing its scenario dispatcher.
    routes = (HERE / "route207.py").read_text().split('if "attract" in sys.argv:')[0]
    exec(routes, globals())
    assert bool(cart[44:77].startswith(b"PD M207 SEWERS")) == rom_is_new
    if phase == "create":
        start207()
        assert state()[8] == value_arg()
    else:
        loadcard("cross")
        tap(32)
        settle()
        assert state()[2] == 1 and state()[8] == value_arg()
    assert word(0x9800) == 1 and not d.errors25()
    snap(phase)
    if phase == "create":
        save("cross")
        Path("before.bin").write_bytes(packed() + terrain())
    else:
        op(4, 28)
        assert packed() + terrain() == Path("before.bin").read_bytes()
    if rom_is_new:
        settle()
        plane = sewer_marks()
        counts = {16: 0, 18: 0}
        screen = terrain()
        vision = C.string_at(w + 0x3400, 1024)
        for x in range(21):
            for y in range(13):
                pos = (word(0x2B4) + y) * 32 + word(0x2B2) + x
                if not vision[pos] or pos in state()[32:36]:
                    continue
                if screen[pos] not in (1, 4):
                    continue
                code = plane[pos] or screen[pos]
                tile = word(0x4000 + 4*(13*x + y))
                assert tile == code + 9, (x, y, pos, tile, code)
                if code in counts:
                    counts[code] += 1
        print("DECOR", counts)
        assert counts[16] and counts[18], counts
    print("PASS", phase, frames, sha)


def compare(bench, bios, old, new, out):
    if not __debug__:
        raise ValueError("Python assertions required")
    out.mkdir()
    for system in ("aes", "mvs"):
        for reverse in (False, True):
            folder = (out / (system + ("-back" if reverse else "-forward"))).resolve()
            folder.mkdir()
            for f in "checks.py session.py probe.py reference.py compact203.py lire_carte.py bench.so".split():
                shutil.copyfile(bench / f, folder / f)
            env = dict(os.environ, PD_BENCH=str(folder), PD_BIOS=str(bios.resolve()))
            for phase in ("create", "load"):
                sewers = (phase == "create") == reverse
                shutil.copyfile(new if sewers else old, folder / "demo.neo")
                with (folder / (phase + ".log")).open("xb") as log:
                    subprocess.run(
                        [sys.executable, "-IBu", str(Path(__file__).resolve()), system,
                         "0", "boundary", "seed", "177", phase, str(int(sewers))],
                        cwd=folder, env=env, stdout=log, stderr=subprocess.STDOUT,
                        timeout=90, check=True,
                    )
            print("PASS", folder.name, flush=True)
    print("OK cross 4 cases 8 boots")


if __name__ == "__main__":
    if sys.argv[1:2] in (["aes"], ["mvs"]):
        on_console(bool(int(sys.argv[-1])), sys.argv[-2])
    else:
        cli = argparse.ArgumentParser(description=__doc__)
        for arg in ("bench", "bios", "old", "new", "out"):
            cli.add_argument(arg, type=Path)
        compare(**vars(cli.parse_args()))
