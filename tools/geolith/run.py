"""Run a prepared M201 bench in a new private directory on every invocation."""
from pathlib import Path
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

if len(sys.argv) != 2 or not __debug__:
    raise SystemExit("Use python3 -IB run.py BIOS_DIRECTORY")
bios = Path(sys.argv[1]).resolve(strict=True)
base = Path(__file__).resolve().parent
env = dict(os.environ, TZ="UTC", PD_BIOS=str(bios))
for key in list(env):
    if key.startswith("PYTHON"):
        del env[key]

for archive, chip in [("aes.zip", "neo-epo.bin"), ("neogeo.zip", "sp-u2.sp1")]:
    names = [chip, "000-lo.lo"]
    if archive == "neogeo.zip":
        names.extend(["sfix.sfix", "sm1.sm1"])
    with zipfile.ZipFile(bios / archive) as z:
        for name in names:
            if z.namelist().count(name) != 1 or z.getinfo(name).file_size != 131072:
                raise SystemExit(f"{archive}: expected one 128 KiB {name} at archive root")
            print(archive, name, hashlib.sha256(z.read(name)).hexdigest())

work = Path(tempfile.mkdtemp(prefix="results-", dir=base))
print("Results:", work, flush=True)
env["PD_BENCH"] = str(work)
for src in (base / "input").iterdir():
    shutil.copyfile(src, work / src.name)
for manifest in ["legacy.sha256", "CARDS-SHA256.txt", "ROM-SHA256.txt"]:
    subprocess.run(["sha256sum", "--quiet", "-c", manifest], cwd=work, check=True)
for suffix, alias in [("", "demo"), ("-Finale", "duel"), ("-Arcade", "arcade")]:
    (work / f"Pixel-Dungeon-M201{suffix}.neo").rename(work / f"{alias}.neo")
if hashlib.sha256((work / "scenarios.txt").read_bytes()).hexdigest() != (
        "83973160a1a2b8ceb49140f885a8173e7e969c22f9b52bb9204baf20b6914ec1"):
    raise SystemExit("Unexpected M201 scenario list")
subprocess.run([sys.executable, "-Bu", "qualifier.py", "--run"],
               cwd=work, env=env, check=True)
subprocess.run([sys.executable, "-IB", base / "audit.py", work],
               cwd=work, env=env, check=True)
