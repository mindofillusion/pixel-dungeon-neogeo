"""Cross-ROM, cross-BIOS card round trip. Run only on an isolated public bench."""
from pathlib import Path
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile


def child():
    exec(open("persistence.py").read().split("blank=card()")[0],globals())
    from compact203 import M5, M6, pack, unpack
    from lire_carte import extraire
    operation = sys.argv[2]
    tap(16)
    if operation.startswith("start"):
        tap(9);tap(9)
        assert meta(24)==(5 if operation=="start5" else 6)
    else:
        source=Path(sys.argv[3])
        assert d.geo_savedata_load(2,os.fsencode(source))==1
        before=card()
        assert before==source.read_bytes()
        if operation=="reject":
            checkpoint=C.string_at(w+0x5b00,832)
            op(4,28)
            manual=C.string_at(w+0x5000,832)
            fail(2,37)
            assert manual==C.string_at(w+0x5000,832)
            assert checkpoint==C.string_at(w+0x5b00,832)
            assert extraire(card())[:32]==M6
            assert d.errors25()==0
            print("OK M6 refused by M201, card and both RAM slots unchanged")
            return
        op(2,27)
        assert card()==before
        data=extraire(before)
        assert ram()==(data if data[:32]==M5 else unpack(data))
        assert meta(24)==(6 if operation=="continue6" else 5)
        for key in (4,2,8,1,128,128,9,4):
            tap(key)
    op(1,26)
    payload=extraire(card())
    assert payload[:32]==(M5 if meta(24)==5 else M6)
    assert payload==(ram() if meta(24)==5 else pack(ram()))
    dest=Path(sys.argv[4])
    assert d.geo_savedata_save(2,os.fsencode(dest))==1
    assert card()==dest.read_bytes()
    assert d.errors25()==0 and state()[7]==0
    print("OK",sys.argv[1],operation,meta(24),state()[14],hashlib.sha256(payload).hexdigest())


def main(bench,bios,old,new):
    if hashlib.sha256(old.read_bytes()).hexdigest()!="f58cbe11c4e69ba5e1bca701aac33cebc1c00455337a8112801d1035b692e952":
        raise ValueError("M201 campaign required")
    print("M206",hashlib.sha256(new.read_bytes()).hexdigest(),flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        def run(rom,machine,op,source,dest):
            work=base/dest
            work.mkdir()
            for f in bench.glob("*.py"):
                shutil.copyfile(f,work/f.name)
            shutil.copyfile(bench/"bench.so",work/"bench.so")
            shutil.copyfile(rom,work/"demo.neo")
            shutil.copyfile(__file__,work/"relay.py")
            card=base/(dest+".mcr")
            env=dict(os.environ,PD_BENCH=str(work),PD_BIOS=str(bios),TZ="UTC")
            subprocess.run([sys.executable,"-Bu","relay.py",machine,op,
                            source or "-",card],cwd=work,env=env,check=True)
            return card
        for first,second in (("aes","mvs"),("mvs","aes")):
            original=run(old,first,"start5",None,first+"5")
            expected=run(old,second,"continue5",original,first+"reference")
            written=run(new,second,"continue5",original,first+"round")
            assert expected.read_bytes()==written.read_bytes()
            run(old,first,"continue5",written,first+"readback")
            modern=run(new,first,"start6",None,first+"6")
            run(old,second,"reject",modern,first+"refused")
            run(new,second,"continue6",modern,first+"current")
            print("OK",first,second,"M201 > M206 > M201 and M6",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    if len(sys.argv)>1 and sys.argv[1] in ("aes","mvs"):
        child()
    else:
        cli=argparse.ArgumentParser(description=__doc__)
        for name in ("bench","bios","old","new"):
            cli.add_argument(name,type=lambda s:Path(s).resolve(strict=True))
        main(**vars(cli.parse_args()))
