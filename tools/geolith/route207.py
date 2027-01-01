"""Controller-only campaign integration test, using the public Geolith bench."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
exec(Path("checks.py").read_text().split("if __name__==")[0])


def settle():
    for n in range(500):
        if not word(0x22E) and not state()[16]:
            go(5)
            if not word(0x22E) and not state()[16]:
                assert not d.errors25()
                return
        go()
    raise AssertionError(("stall", state()))


def doors():
    return [word(0x9840 + 2 * i) for i in range(word(0x9830))] if word(0x9800) else []


def fuel(p):
    return C.c_uint8.from_address(w + 0xA400 + p).value


def move(target):
    for _ in range(260):
        s = state()
        if s[1] == target:
            return
        assert s[3] and not s[7], s
        if s[3] < 14 and s[6]:
            tap(64)
            continue
        t = bytearray(terrain())
        for i in doors():
            if t[i] == 4 or (t[i] == 12 and word(0x9DC0 if fuel(i) else 0x9D90)):
                t[i] = 5
        road = paths(t, s[1])[target]
        key = road[0]
        q = s[1] + {1: -32, 2: 32, 4: -1, 8: 1}[key]
        if terrain()[q] == 4:
            key = 128
        if terrain()[q] == 12:
            snap("unlock" + str(s[2]))
        for pos in s[32:36]:
            if pos and pos - s[1] in (32, -32, 1, -1):
                key = {32: 2, -32: 1, 1: 8, -1: 4}[pos - s[1]]
                break
        tap(key)
        if word(0x9DB2) == 2:
            tap(16)
        if state()[1] == s[1] and state()[14] == s[14]:
            raise AssertionError(("blocked", s, key, q, terrain()[q]))
    raise AssertionError(("timeout", target, state()))


def packed():
    from compact203 import pack_campaign, unpack_campaign

    ext = C.string_at(w + 0x9B00, 140)
    slow = word(0x9DB6)
    disk = pack_campaign(ram(), ext, slow)
    assert unpack_campaign(disk) == (ram(), ext, slow)
    return disk


NATURE = cart[44:77].startswith(b"PD M207 NATURE")
LAYOUT = 12 if NATURE else 11


def sewer_marks():
    # Ignore non-visual bytes such as the open/closed state of a chest.
    if not NATURE or state()[2] > 4 or not word(0x9800):
        return b""
    return bytes(c if c in (2, 14, 16, 18) else 0 for c in C.string_at(w + 0xA800, 1024))


def compare():
    op(4, 28)
    before = ram(), terrain(), C.string_at(w + 0x9B00, 140), sewer_marks()
    assert word(0x501A) == (8 if NATURE else 7) and C.string_at(w + 0x5000, 832) == packed()
    tap(128)
    op(8, 29)
    settle()
    after = ram(), terrain(), C.string_at(w + 0x9B00, 140), sewer_marks()
    for a1, b1 in zip(before, after):
        assert a1 == b1, [(i, x, y) for i, (x, y) in enumerate(zip(a1, b1)) if x != y][:16]


def signature(include_decor=True):
    return (
        ram()
        + terrain()
        + C.string_at(w + 0x9B00, 140)
        + struct.pack(">HHH", word(0x9D90), word(0x9DB6), word(0x9DC0))
        + (sewer_marks() if include_decor else b"")
    )


def writecard(label):
    save(label)
    from lire_carte import extraire, lecture

    assert extraire(card()) == packed()
    assert all("M207" in lecture(card(), lang) for lang in (True, False))
    Path(label + ".sig").write_bytes(signature())
    print("CARD", label, card().find(b"PD68"), state()[2], frames, flush=True)


def restart(label):
    loadcard(label)
    initial = card()
    if state()[7] == 4:
        tap(32)
    else:
        op(2, 27)
    settle()
    ref = Path(label + ".sig").read_bytes()
    # A 6/7 cross-version check deliberately allows new cosmetic marks.
    # Require the entire logical state, access flags and collision map.
    migration = "migration" in sys.argv
    actual = signature(include_decor=not migration)
    assert initial == card() and actual == ref, (
        state(),
        [(i, x, y) for i, (x, y) in enumerate(zip(ref, actual)) if x != y][:8],
    )
    if migration:
        from lire_carte import extraire

        assert ram()[169] == 11 and NATURE == ("classic" not in sys.argv)
        assert state()[2] == (26 if label == "amulet" else int(label))
        assert extraire(initial) == packed()
        if NATURE:
            save(label)
            assert extraire(initial) == extraire(card())
    snap("resume" + label)
    print("PASS restart", label, frames, sha)


def oldcard():
    assert d.geo_savedata_load(2, b"05-Goo.mcr") == 1
    initial = card()
    tap(32)
    settle()
    assert (
        state()[2] == 5
        and not state()[7]
        and ram()[169] < 11
        and not word(0x9800)
        and card() == initial
    ), state()
    op(4, 28)
    assert word(0x501A) in (5, 6)
    op(8, 29)
    settle()
    assert state()[2] == 5
    print("PASS legacy", ram()[169], frames, sha)


def start207():
    if any(flag in sys.argv for flag in ("boundary", "sewer", "gardens")):
        # Enter a five-digit seed through the title editor, starting at 00001.
        go(7, 129)
        go(7)
        assert word(0x4EC) == 1
        for _ in range(4):
            tap(4)
        for digit in f"{value_arg()-1:05d}":
            for _ in range(int(digit)):
                tap(1)
            tap(8)
        tap(16)
        assert not word(0x4EC) and state()[8] == value_arg()
    elif "seed" in sys.argv:
        value = int(sys.argv[sys.argv.index("seed") + 1])
        for _ in range((value - 1) % 65536 if value < 32769 and value else (1 - value) % 65536):
            tap(1 if 0 < value < 32769 else 2)
    for _ in range(int(sys.argv[2])):
        tap(8)
    tap(16)
    settle()
    tap(16)
    settle()
    assert ram()[169] == LAYOUT and not state()[7]


def value_arg():
    return int(sys.argv[sys.argv.index("seed") + 1])


def run():
    start207()
    if "seed" in sys.argv:
        assert state()[8] == value_arg(), state()
    if "cards" in sys.argv:
        writecard("begin")
    for level in range(1, 26):
        s = state()
        print(
            "IN",
            level,
            s[2],
            s[3],
            s[4],
            s[6],
            s[8],
            s[14],
            s[22:24],
            s[32:36],
            s[40:42],
            len(doors()),
            flush=True,
        )
        assert s[2] == level and not s[7] and s[1] == s[22]
        if meta(86) >= 26 and ram()[85] and level % 5:
            tap(32)
            tap(64)
            tap(16)
        if level % 5 == 0:
            fight()
        else:
            for number in range(word(0x9830)):
                key = word(0x9D10 + 2 * number)
                if not key:
                    continue
                layout = bytearray(terrain())
                for i in doors():
                    if layout[i] == 4:
                        layout[i] = 5
                if key not in paths(layout, s[1]):
                    continue
                print("KEY", level, key, word(0x9840 + 2 * number), word(0x9D90), flush=True)
                assert terrain()[key] == 36, (key, terrain()[key])
                move(key)
                counter = 0x9DC0 if fuel(key) else 0x9D90
                old = word(counter)
                tap(16)
                assert word(counter) == old + 1 and terrain()[key] == 1, state()
                if old == 0:
                    snap("key" + str(level))
            if level in (6, 11, 16, 21):
                move(terrain().index(27))
                for _ in range(2):
                    if state()[4] < 10:
                        break
                    tap(16)
                    assert state()[58] == 10
                    tap(16)
            move(s[40])
            tap(16)
            assert state()[18] & 1, state()
            if level in (1, 6, 11, 16, 21):
                tap(32)
                tap(64)
                tap(4 if level in (1, 21) else 8)
                tap(16)
            if level in (1, 2, 3, 4, 7, 12, 17):
                move(s[41])
                tap(16)
                if word(0x458) and not state()[18] & 2:
                    for _ in range(20):
                        a = state()
                        if not a[35]:
                            break
                        tap(paths(terrain(), a[1])[a[35]][0])
                    assert state()[19] & 8, state()
                    move(s[41])
                    tap(16)
                assert state()[18] & 2, state()
        if "boundary" in sys.argv and level == int(sys.argv[-1]):
            assert len(doors()) == 29
            gate = doors()[28]
            move(gate)
            assert terrain()[gate] == 6
            compare()
            assert ram()[283 + 20 * (level - 1)] & 3 == 1
            writecard("gate")
            print("GATE", level, gate, word(0x9830), frames)
        move(state()[23])
        if level % 5 == 4:
            while state()[3] < 29 and state()[6]:
                tap(64)
        compare()
        if "cards" in sys.argv and ("migration" in sys.argv or level in (1, 5, 11, 19, 24, 25)):
            writecard(str(level))
        if "gardens" in sys.argv and level in (3, 8, 13, 18, 23):
            assert NATURE and ram()[169] == 12
            writecard("garden" + str(level))
        snap("exit" + str(level))
        if "sewer" in sys.argv:
            assert NATURE and ram()[169] == 12
            writecard("sewer" + str(level))
            if level == 4:
                print("PASS sewer", frames, sha)
                return
        tap(16)
        settle()
    assert state()[2] == 26
    move(132)
    tap(16)
    assert meta(40) == 1 and terrain()[132] == 29
    snap("amulet")
    if "cards" in sys.argv:
        writecard("amulet")
    for level in range(26, 0, -1):
        assert state()[2] == level
        print("UP", level, state()[3], state()[6], state()[14], flush=True)
        for _ in range(200):
            s = state()
            if s[1] == s[22]:
                break
            assert not s[7] and s[3], s
            tap(64 if s[3] < 14 and s[6] else 128)
        assert state()[1] == state()[22], state()
        tap(16)
        settle()
    assert state()[7] == 3 and not d.errors25()
    snap("victory")
    print("PASS", name, frames, sha)


def fall(seed):
    for _ in range(seed - 1):
        tap(1)
    start207()
    s = state()
    assert s[8] == seed, s
    holes = C.string_at(w + 0xA000, 1024)
    assert any(holes), (seed, word(0x9DB8))
    layout = bytearray(terrain())
    for i in doors():
        if layout[i] == 4:
            layout[i] = 5
    coords = paths(layout, s[1])
    _, q, k = min(
        (len(coords[p]), p, k)
        for p in coords
        for k, off in [(1, -32), (2, 32), (4, -1), (8, 1)]
        if holes[p + off]
    )
    move(q)
    while state()[3] < 20 and state()[6]:
        tap(64)
    hp = state()[3]
    old = ram()
    tap(k)
    snap("chasm")
    assert word(0x9DB2) == 1 and state()[1] == q
    tap(32)
    assert not word(0x9DB2) and ram() == old and state()[1] == q
    tap(k)
    tap(16)
    settle()
    snap("landing")
    s = state()
    print(
        "FALL",
        seed,
        hp,
        s[3],
        s[2],
        s[1],
        word(0x9DB4),
        word(0x9DB6),
        word(0x9D94),
        word(0x448),
        word(0x7012),
    )
    assert s[2] == 2 and s[1] == word(0x9DB4) and word(0x9DB6) == 10
    assert word(0x448) // 3 <= hp - s[3] <= word(0x448) // 2
    assert C.c_uint8.from_address(w + 0x7012).value == 28
    compare()
    if "cards" in sys.argv:
        writecard("fall")
    if word(0x9D94) != 65535:
        keys = [word(0x9D10 + i * 2) for i in range(len(doors()))]
        key = next(x for x in keys if x and x in paths(terrain(), s[1]))
        move(key)
        tap(16)
        assert word(0x9D90) == 1
        move(s[22])
        assert word(0x9D90) == 0
        compare()
    print("PASS fall", seed, frames, sha)


def access():
    start207()
    for fire in (True, False):
        gate = next(p for p in doors() if terrain()[p] == 12 and bool(fuel(p)) == fire)
        item = word(0x9D10 + doors().index(gate) * 2)
        count = 0x9DC0 if fire else 0x9D90

        def approach():
            paths0 = paths(terrain(), state()[1])
            _, neighbor, key = min(
                (len(paths0[gate - off]), gate - off, key)
                for key, off in [(1, -32), (2, 32), (4, -1), (8, 1)]
                if gate - off in paths0
            )
            move(neighbor)
            return key

        key = approach()
        turn = state()[14]
        tap(key)
        assert state()[14] == turn and terrain()[gate] == 12 and not word(count)
        snap("missing" + str(fire))
        move(item)
        tap(16)
        assert word(count) == 1
        compare()
        key = approach()
        old = ram()
        turn = state()[14]
        tap(key)
        if fire:
            assert word(0x9DB2) == 2 and word(count) == 1
            snap("fire")
            tap(32)
            assert ram() == old and not word(0x9DB2)
            tap(key)
            tap(16)
        assert (
            state()[14] == turn + 1
            and not word(count)
            and terrain()[gate] == (1 if fire else 5)
        ), (state(), gate, terrain()[gate], word(count))
        snap("open" + str(fire))
        compare()
        move(gate)
        assert terrain()[gate] == (1 if fire else 6)
        compare()
    print("PASS access", state()[8], frames, sha)


def storage():
    start207()
    original = signature()
    assert word(0x5B1A) == (8 if NATURE else 7)
    tap(128)
    op(4, 28)
    saved = signature()
    assert saved != original
    tap(32)
    tap(128)
    tap(16)
    assert state()[7] == 4
    tap(64)
    settle()
    assert (
        state()[9] == 92
        and signature()[:56] + signature()[60:] == original[:56] + original[60:]
    ), [(i, x, y) for i, (x, y) in enumerate(zip(signature(), original)) if x != y][:16]
    op(8, 29)
    settle()
    assert signature() == saved
    if "ram" in sys.argv:
        for key in (1, 2):
            op(key, 31)
            assert signature() == saved
    else:
        writecard("safe")
        good = card()
        base = good.index(b"PD68") - 20
        for offset, value in [
            (644, None),
            (27, 6),
            (169, 10),
            (785, 11),
            (786, 1),
            (799, 1),
            (169, 11 if NATURE else 12),
        ]:
            bad = bytearray(good)
            if value is None:
                bad[base + offset] ^= 1
            else:
                bad[base + offset] = value
                block = bad[base : base + 832]
                struct.pack_into(">I", bad, base + 56, zlib.crc32(block[:56] + block[60:]))
            Path(name + "bad.mcr").write_bytes(bad)
            loadcard("bad")
            op(2, 37)
            assert signature() == saved and card() == bad, (offset, value)
        loadcard("safe")
        op(2, 27)
        settle()
        assert signature() == saved
    print("PASS storage", pins, frames, sha)


def previous(write):
    if write:
        tap(16)
        settle()
        assert ram()[169] == 10
        save("m206")
        Path("classic.map").write_bytes(terrain())
    else:
        loadcard("m206")
        old = card()
        tap(32)
        settle()
        verify("m206")
        assert old == card() and ram()[169] == 10 and not word(0x9800)
        assert terrain() == Path("classic.map").read_bytes()
        save("classic")
        from lire_carte import extraire

        assert extraire(card()) == extraire(old)
    print("PASS M206", write, frames, sha)


if "attract" in sys.argv:
    # Reuse M184 after its checks.py bootstrap.
    script = Path("attract184.py").read_text()
    exec(script[script.index("name+=") :])
    assert d.errors25() == 0 and ram()[169] == 10
    tap(16)
    settle()
    assert ram()[169] == LAYOUT and word(0x9800) == 1
    print("PASS attract", frames, sha)
elif "previous" in sys.argv:
    previous("write" in sys.argv)
elif "storage" in sys.argv:
    storage()
elif "access" in sys.argv:
    access()
elif "restart" in sys.argv:
    restart(sys.argv[-1])
elif "old" in sys.argv:
    oldcard()
elif "fall" in sys.argv:
    fall(int(sys.argv[-1]))
else:
    run()
