"""Visual and bidirectional card compatibility checks against M207-Campaign."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent


# Entries use the same taps as the player guide. Check visible tiles both
# before the save and on a fresh machine, without writing to emulated RAM.
VISITS = {
    "bridge": (1865, 744, [8]*5 + [1]*3 + [4]*2 + [1, 1, 8], {6541: 7, 18: 14}),
    "stripes": (1050, 906, [8]*7, {6541: 15, 26: 12}),
}


def visit(name, returning):
    seed, target, keys, expected = VISITS[name]
    if returning:
        restart(name)
    else:
        start207()
        for key in keys:
            tap(key)
        settle()
    assert NATURE and ram()[169] == 12 and state()[8] == seed
    assert state()[1] == target and sewer_marks()[target] == 14
    visible = C.string_at(w + 0x3400, 1024)
    tiles = []
    for x in range(21):
        for y in range(13):
            pos = (word(0x2B4) + y)*32 + word(0x2B2) + x
            if visible[pos]:
                tiles.append(word(0x4000 + 4*(13*x + y)))
    counts = {tile: tiles.count(tile) for tile in expected}
    assert counts == expected, (counts, expected)
    if not returning:
        snap(name)
        compare()
        writecard(name)
    print("PASS", name, "resume" if returning else "play", seed, target, counts, sha)


def on_console(rom_is_new, phase):
    # Reuse the controller driver without executing its scenario dispatcher.
    routes = (HERE / "route207.py").read_text().split('if "attract" in sys.argv:')[0]
    exec(routes, globals())
    assert (NATURE or cart[44:77].startswith(b"PD M207 SEWERS")) == rom_is_new
    if phase.removesuffix("-resume") in VISITS:
        visit(phase.removesuffix("-resume"), phase.endswith("-resume"))
        return
    if phase == "reject":
        start207()
        old = signature()
        loadcard("cross")
        inserted = card()
        op(2, 37)
        assert old == signature() and card() == inserted
        print("PASS reject", frames, sha)
        return
    if phase == "create":
        start207()
        assert state()[8] == value_arg()
        if NATURE:
            snap("start308")
            route.clear()
            move(360)
            print("PATH", route)
            settle()
            assert terrain()[360] == 9
            snap("pool308")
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
        save("cross")
        assert packed() + terrain() == Path("before.bin").read_bytes()
    if rom_is_new:
        settle()
        plane = sewer_marks()
        counts = {16: 0, 18: 0, 2: 0, 17: 0}
        screen = terrain()
        vision = C.string_at(w + 0x3400, 1024)
        for x in range(21):
            for y in range(13):
                pos = (word(0x2B4) + y) * 32 + word(0x2B2) + x
                if not vision[pos] or pos in state()[32:36]:
                    continue
                if screen[pos] not in (1, 4) and not (ram()[169] == 12 and screen[pos] == 2):
                    continue
                code = plane[pos] or screen[pos]
                if screen[pos] == 2:
                    code = 17
                tile = word(0x4000 + 4*(13*x + y))
                assert tile == (6541 if code == 14 else code + 9), (x, y, pos, tile, code)
                if code in counts:
                    counts[code] += 1
        print("DECOR", counts)
        assert counts[16] and counts[18], counts
        if NATURE and ram()[169] == 12:
            # Tagged slots reuse the original 48 visible water addresses.
            assert 0 < word(0x478) <= 48
            slots = [word(0x47a + 2*i) for i in range(word(0x478))]
            streams = [v & 0x3fff for v in slots if v & 0x8000]
            ripples = [v & 0x3fff for v in slots if v & 0x4000]
            assert len(streams) == 3 and sorted(ripples) == sorted(p+2 for p in streams), slots
            phases = set()
            turns = state()[14]
            for _ in range(40):
                go()
                assert state()[14] == turns and not d.errors25()
                def tile_at(addr):
                    return int.from_bytes(C.string_at(d.vram()+2*addr, 2), "little")
                values = {tile_at(p) for p in streams}
                assert len(values) == 1, values
                frame = values.pop()
                assert 6521 <= frame <= 6530, (slots, frame)
                assert {tile_at(p) for p in ripples} == {frame+10}
                phases.add(frame)
            assert len(phases) == 10
            print("SINK", len(streams), len(phases), "turns", state()[14]-turns)
    print("PASS", phase, frames, sha)


def compare(bench, bios, old, new, out):
    if not __debug__:
        raise ValueError("Python assertions required")
    out.mkdir()
    for system in ("aes", "mvs"):
        cases = {"forward": (("create", False), ("load", True), ("return", False))}
        if new.read_bytes()[44:77].startswith(b"PD M207 NATURE"):
            cases["fresh"] = (("create", True), ("reject", False), ("resume", True))
            for name in VISITS:
                cases[name] = ((name, True), (name + "-resume", True))
        else:
            cases["back"] = (("create", True), ("load", False), ("return", True))
        for label, phases in cases.items():
            folder = (out / (system + "-" + label)).resolve()
            folder.mkdir()
            for f in "checks.py session.py probe.py reference.py compact203.py lire_carte.py bench.so".split():
                shutil.copyfile(bench / f, folder / f)
            env = dict(os.environ, PD_BENCH=str(folder), PD_BIOS=str(bios.resolve()))
            seed = VISITS[label][0] if label in VISITS else (308 if label == "fresh" else 177)
            for phase, sewers in phases:
                shutil.copyfile(new if sewers else old, folder / "demo.neo")
                with (folder / (phase + ".log")).open("xb") as log:
                    subprocess.run(
                        [sys.executable, "-IBu", str(Path(__file__).resolve()), system,
                         "0", "boundary", "seed", str(seed), phase, str(int(sewers))],
                        cwd=folder, env=env, stdout=log, stderr=subprocess.STDOUT,
                        timeout=90, check=True,
                    )
            print("PASS", folder.name, flush=True)
    print("OK cross", 2*len(cases), "cases", 2*sum(map(len, cases.values())), "boots")


if __name__ == "__main__":
    if sys.argv[1:2] in (["aes"], ["mvs"]):
        on_console(bool(int(sys.argv[-1])), sys.argv[-2])
    else:
        cli = argparse.ArgumentParser(description=__doc__)
        for arg in ("bench", "bios", "old", "new", "out"):
            cli.add_argument(arg, type=Path)
        compare(**vars(cli.parse_args()))
