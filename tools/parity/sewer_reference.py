"""Compare actual SEWERS207 planes with the supplied SewerLevel.decorate loops."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import tempfile
import zipfile


SOURCE = "008c7d4150677fe59fb13391edef061a7203215e9ba2084fc1eca1715fff41cd"
RECORD = 4 * 2048 + 20
JAVA = r"""
import java.io.*;
class SewerCheck {
    // Limit this adapter to the only terrain symbols used by the two passes.
    static final class Terrain {
        static final int WALL=4, WATER=9, EMPTY=1, WALL_DECO=18, EMPTY_DECO=16,
                         GRASS=2, HIGH_GRASS=15;
    }
    static final int WIDTH=32, LENGTH=1024;
    static final class Random {
        static int value;
        static float Float() {
            value=(25173*value+13849)&65535;
            return value/65536f;
        }
        static int Int(int n) {
            value=(25173*value+13849)&65535;
            return (value*n)>>>16;
        }
    }
    /*NATURE*/
    static void decorate(byte[] map) {
        /*PAINT*/
    }
    public static void main(String[] args) throws IOException {
        int base=Integer.parseInt(args[0]), count=Integer.parseInt(args[1]);
        int walls=0, floors=0, wet=0, dry=0;
        byte[] before=new byte[LENGTH], actual=new byte[LENGTH];
        try (DataInputStream in=new DataInputStream(
                 new BufferedInputStream(new FileInputStream(args[2])))) {
            for (int seed=base;seed<base+count;seed++) {
                for (int depth=1;depth<=24;depth++) {
                    if (depth%5==0) continue;
                    if (depth<=4) {
                        in.readFully(before);
                        in.readFully(actual);
                        /*COMPARE*/
                        Random.value=(seed^(40503*depth))&65535;
                        decorate(before);
                        for (int i=0;i<LENGTH;i++) {
                            if (before[i]!=actual[i]) throw new IOException(
                                "seed="+seed+" depth="+depth+" cell="+i+
                                " Java="+before[i]+" ROM="+actual[i]);
                            if (actual[i]==Terrain.WALL_DECO) walls++;
                            if (actual[i]==Terrain.EMPTY_DECO) floors++;
                            if (actual[i]==Terrain.WATER) wet++;
                            if (actual[i]==Terrain.EMPTY) dry++;
                        }
                    }
                    if (in.readUnsignedByte()>29) throw new IOException("threshold count");
                }
            }
            if (in.read()!=-1) throw new IOException("unexpected trailing data");
        }
        if (walls==0 || floors==0 || dry==0 || wet==0)
            throw new IOException("missing terrain coverage");
        System.out.println(base+" "+count+" "+walls+" "+floors+" "+wet+" "+dry/*COUNTS*/);
    }
}
"""


def extract(archive, nature=False):
    with zipfile.ZipFile(archive) as z:
        entry, = (n for n in z.namelist()
                  if n.endswith("/src/com/watabou/pixeldungeon/levels/SewerLevel.java"))
        data = z.read(entry)
    if hashlib.sha256(data).hexdigest() != SOURCE:
        raise ValueError("SewerLevel.java changed. Review before running upstream code.")
    method = data.decode().split("protected void decorate() {", 1)[1]
    # The next loop places a flammable sign. It is not presentation-only.
    loops, _ = method.split("while (true)", 1)
    if loops.count("Random.Int(") != 3:
        raise ValueError("Unexpected draw sites")
    source = JAVA.replace("/*PAINT*/", loops)
    if nature:
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from oracle import fixture
        source = (source.replace("/*NATURE*/", fixture(archive, "SewerNature.java.in"))
                  .replace("/*COMPARE*/", "nature(in,seed,depth,before);")
                  .replace("/*COUNTS*/", '+ " " +wetCells+" "+lowGrass+" "+highGrass'))
    return source


def verify(archive, directory, count, nature=False):
    if count != 65536 and not 1 <= count <= 4096:
        raise ValueError("Expected 1..4096 seeds or the complete set")
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "SewerCheck.java"
        source.write_text(extract(archive, nature))
        subprocess.run(["javac", "-proc:none", str(source)], check=True)
        print("first count walls floors water plain_floor" +
              (" nature_water low high" if nature else ""), flush=True)
        totals = [0] * (7 if nature else 4)
        for base in range(0, count, 4096):
            size = min(count, 4096)
            a, b = [directory / f"{system}-{base}.bin" for system in ("aes", "mvs")]
            if a.stat().st_size != size * (RECORD + (8192 if nature else 0)) or a.read_bytes() != b.read_bytes():
                raise ValueError(f"{base}: incomplete or mismatched AES/MVS traces")
            line = subprocess.check_output(
                ["java", "-cp", work, "SewerCheck", str(base), str(size), str(a)],
                text=True,
            ).strip()
            print(line, flush=True)
            for i, value in enumerate(line.split()[2:]):
                totals[i] += int(value)
        print("PASS", count * 4, "floors", *totals)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive", type=Path)
    cli.add_argument("directory", type=Path)
    cli.add_argument("--count", type=int, default=65536)
    cli.add_argument("--nature", action="store_true")
    verify(**vars(cli.parse_args()))
