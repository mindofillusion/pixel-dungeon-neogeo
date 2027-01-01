"""Run selected Watabou methods under a JDK, never an unreviewed archive.

Only the methods named in this file are inserted into the temporary fixture.
No Android classes, no Gradle, no assets or external game engine required.
"""
import argparse
import hashlib
import re
import subprocess
import tempfile
from pathlib import Path

from upstream import JAVA, snapshot

ZIP_SHA = "fb9acac2c3d94f8cbec2bde628c588cfdea85e5a5c36df2fcbdeda43aebc96fa"
ROOT = Path(__file__).resolve().parent
REFERENCE = ROOT / "watabou.tsv"


def fixture(archive, template_name="Oracle.java.in"):
    # Independent of the mutable upstream.json used to review a future ZIP.
    import io
    content = Path(archive).read_bytes()
    if hashlib.sha256(content).hexdigest() != ZIP_SHA:
        raise ValueError("This runner accepts only the audited ca458a2 archive")
    _, sources = snapshot(io.BytesIO(content))

    def extract(match):
        path, signature = match.groups()
        text = sources[JAVA + path + ".java"].decode().replace("\r", "")
        if text.count(signature) != 1:
            raise ValueError(signature)
        start = text.index(signature)
        if "static final" in signature:
            return text[start:text.index(";", start) + 1]
        # Use the declaration's enclosing indentation. Door.set lives one
        # level deeper than Room.connect in this exact archive.
        indent = re.match(r"[ \t]*", text[text.rfind("\n", 0, start)+1:start])[0]
        close = "\n" + indent + "}"
        return text[start:text.index(close, start) + len(close)]

    template = (ROOT / template_name).read_text(encoding="utf-8")
    return re.sub(r"@@([^@\n]+):([^@\n]+)@@", extract, template)


def run(archive):
    source = fixture(archive)
    with tempfile.TemporaryDirectory() as work:
        Path(work, "Oracle.java").write_text(source, encoding="utf-8")
        subprocess.run(["javac", "-proc:none", "-encoding", "UTF-8", "-classpath", ".",
                        "Oracle.java"], cwd=work, check=True)
        return subprocess.check_output(["java", "-cp", ".", "Oracle"], cwd=work,
                                       text=True, encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive")
    cli.add_argument("--print", action="store_true", dest="show")
    args = cli.parse_args()
    output = run(args.archive)
    if args.show:
        print(output, end="")
    elif output != REFERENCE.read_text(encoding="utf-8"):
        raise SystemExit("Watabou trace differs. Inspect --print before accepting any changes.")
    else:
        print(len(output.splitlines()) - 1, "Watabou vectors reproduced")
