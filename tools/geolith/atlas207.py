"""Controller-only exploration and room replay on an unmodified M207 Atlas cartridge."""
import argparse
from collections import deque
import array
import csv
import hashlib
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys

DEPTHS=tuple(d for d in range(1,25) if d%5)
DIRECTIONS=((-32,1),(32,2),(-1,4),(1,8))


def path(cells, start, end):
    prev={start:None}
    todo=deque([start])
    while todo:
        p=todo.popleft()
        if p==end:
            break
        for delta,key in DIRECTIONS:
            q=p+delta
            if q not in prev and cells[q]!=4:
                prev[q]=(p,key)
                todo.append(q)
    result=[]
    while end!=start:
        p,key=prev[end]
        result.append((key,end))
        end=p
    return result[::-1]


def settle(mode):
    for _ in range(220):
        go()
        if (word(0x604)==mode and not word(0x620) and not word(0x606)
                and not word(0x624)):
            go(2)
            assert not d.errors25()
            return
    raise AssertionError(("stalled",mode,word(0x604),word(0x8802),frames))


def press(key,mode):
    for _ in range(10):
        go(1,key)
        if word(0x606)==key:
            break
    else:
        raise AssertionError(("missed",key,word(0x606)))
    settle(mode)


def verify(row):
    seed,depth,attempts,start,end=map(int,row[:5])
    assert (word(0x8800),word(0x8802),word(0x622))==(seed,depth,attempts),row
    cells=terrain()
    assert cells.index(7)==start and cells.index(8)==end
    painted=struct.pack(">HHH",seed,depth,word(0x8c04))+cells
    assert hashlib.sha256(painted).hexdigest()==row[6],("paint",row)
    n,m=word(0x7016),word(0x7018)
    raw=bytearray(struct.pack(">HBB4H",seed,depth,attempts,word(0x7012),word(0x7014),n,m))
    raw+=C.string_at(w+0x701c,3)+C.string_at(w+0x8809,15)
    for k in range(n):
        raw+=C.string_at(w+0x7020+4*k,4)+C.string_at(w+0x7b0d+16*k,1)
    for k in range(m):
        raw+=C.string_at(w+0x7020+4*n+2*k,2)+C.string_at(w+0x8900+2*k,2)
    assert hashlib.sha256(raw).hexdigest()==row[5],("network",row,raw[:30])
    return cells


def sound(key, kind):
    go(90)
    d.audio25.restype=C.c_void_p
    clip=array.array("h")
    for t in range(90):
        go(1,key if t<2 else 0)
        clip.frombytes(C.string_at(d.audio25(),d.count25()*2))
    peak=(min(clip),max(clip))
    assert peak[0]<0<peak[1],(kind,peak)
    print("pcm",kind,len(clip),*peak)
    settle(2)


def survey(cells):
    """Walk a spanning tree in both directions, including all dead ends."""
    start=cells.index(7)
    assert word(0x610)==start
    seen={start}
    stack=[(start,iter(DIRECTIONS))]
    moves=doors=blocked=0
    while stack:
        p,options=stack[-1]
        for delta,key in options:
            q=p+delta
            if q not in seen and cells[q]!=4:
                seen.add(q)
                stack.append((q,iter(DIRECTIONS)))
                break
        else:
            stack.pop()
            if not stack:
                break
            q=stack[-1][0]
            key=dict(DIRECTIONS)[q-p]
        # Check a wall bump on every visit to a dead end.
        if sum(cells[p+off]!=4 for off,_ in DIRECTIONS)==1:
            wall=next(k for off,k in DIRECTIONS if cells[p+off]==4)
            press(wall,2)
            assert word(0x610)==p
            blocked+=1
        press(key,2)
        assert word(0x610)==q,(p,q)
        moves+=1
        if cells[q]==5:
            assert terrain()[q]==6
            doors+=1
        if cells[p]==5:
            assert terrain()[p]==5
    assert seen=={i for i,v in enumerate(cells) if v!=4}
    assert terrain()==cells and word(0x610)==start
    assert moves==2*(len(seen)-1)
    return len(seen),moves,doors,blocked


def child():
    exec(Path("session.py").read_text(),globals())
    go(780)
    assert word(0x600)==0x4154 and word(0x602)==0x4c37
    settle(1)
    if "ram" not in sys.argv:
        assert d.geo_savedata_load(2,b"05-Goo.mcr")==1
        assert card()==Path("05-Goo.mcr").read_bytes()
    initial=card()
    if not aes:
        press(128,1)
    snap("title")
    rows={}
    with open("witnesses.tsv") as src:
        reader=csv.reader(src,delimiter="\t")
        next(reader)
        for row in reader:
            rows[int(row[0]),int(row[1])]=row
    seeds=sorted({k[0] for k in rows})
    if "--quick" in sys.argv:
        seeds=[1,37857]
    if "--survey" in sys.argv:
        seeds=[1,37857,56009,65535]
        # Check both directions of the unsigned boundary and cursor wrap.
        press(32,1)
        for key,expected in [(2,0),(2,65535),(1,0),(8,0),(1,10000),(4,10000),(1,10001)]:
            press(key,1)
            assert word(0x60a)==expected
        totals=[0]*4
        roles=set()
    steps=doors=0
    heard=set()
    for s in seeds:
        press(32,1)
        value=(s-1)%65536
        for i in range(5):
            for _ in range(value%10):
                press(1,1)
            value//=10
            if i<4:
                press(4,1)
        assert word(0x60a)==s
        press(16,2)
        for depth in DEPTHS:
            row=rows[s,depth]
            cells=verify(row)
            start,end=map(int,row[3:5])
            assert word(0x610)==start
            if "--survey" in sys.argv:
                roles.update(C.c_uint8.from_address(w+0x7b0d+16*k).value
                             for k in range(word(0x7016)))
                counts=survey(cells)
                totals=[a+b for a,b in zip(totals,counts)]
                assert card()==initial
                print("survey",sys.argv[1],s,depth,*counts,frames,flush=True)
                press(64,1 if depth==24 else 2)
                continue
            if s==1 and depth in (1,6,11,16,21,22,24):
                snap(f"floor-{depth}")
                press(128,3)
                snap(f"map-{depth}")
                press(128,2)
            for key,dest in path(cells,start,end):
                old=word(0x610)
                if not steps:
                    go(1,key)
                    go(3)
                    assert 0<word(0x624)<8
                    snap("walking")
                    settle(2)
                elif cells[dest] not in heard and cells[dest] in (1,5):
                    sound(key,"door" if cells[dest]==5 else "step")
                    heard.add(cells[dest])
                else:
                    press(key,2)
                assert word(0x610)==dest,(s,depth,key,dest,word(0x610))
                if cells[dest]==5:
                    doors+=1
                    assert terrain()[dest]==6
                    if doors==1:
                        snap("open")
                if cells[old]==5:
                    assert terrain()[old]==5
                    if doors==1:
                        snap("closed")
                steps+=1
            assert terrain()==cells
            if depth!=24:
                if 8 not in heard:
                    sound(16,"stairs")
                    heard.add(8)
                else:
                    press(16,2)
        if "--survey" in sys.argv:
            continue
        # Reverse with the B shortcut, then return to the title via the map.
        for depth in reversed(DEPTHS[:-1]):
            press(32,2)
            row=rows[s,depth]
            verify(row)
            assert word(0x610)==int(row[4])
        press(128,3)
        press(16,1)
        assert card()==initial
        print("route",sys.argv[1],s,steps,frames,flush=True)
    if "--survey" in sys.argv:
        assert not d.errors25() and card()==initial
        print("OK",sys.argv[1],"survey",len(seeds)*len(DEPTHS),"floors",*totals,
              frames,"frames","roles",sorted(roles),sha)
        return
    # Cover map shortcuts, reset, descending and climbing the same staircase.
    press(32,1)
    press(16,2)
    press(128,3)
    press(64,2)
    verify(rows[1,2])
    press(16,2)
    verify(rows[1,1])
    assert word(0x610)==int(rows[1,1][4])
    press(16,2)
    verify(rows[1,2])
    press(32,2)
    press(32,1)
    assert heard=={1,5,8} and doors>0
    assert not d.errors25() and card()==initial
    print("OK",sys.argv[1],len(seeds),"seeds",steps,"steps",doors,"doors",frames,"frames",sha)


def main(bench,bios,rom,output,quick,survey=False):
    output.mkdir()
    for system in ("aes","mvs"):
        work=output/system
        work.mkdir()
        for f in ("probe.py","session.py","bench.so","05-Goo.mcr"):
            shutil.copyfile(bench/f,work/f)
        shutil.copyfile(rom,work/"demo.neo")
        shutil.copyfile(Path(__file__).resolve().parents[1]/"parity/witnesses.tsv",work/"witnesses.tsv")
        args=[sys.executable,"-Bu",str(Path(__file__).resolve()),system]
        if system=="mvs":
            args.append("ram")
        if quick:
            args.append("--quick")
        if survey:
            args.append("--survey")
        subprocess.run(args,cwd=work,env=dict(os.environ,PD_BENCH=str(work.resolve()),
                       PD_BIOS=str(bios.resolve())),check=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    if len(sys.argv)>1 and sys.argv[1] in ("aes","mvs"):
        child()
    else:
        cli=argparse.ArgumentParser(description=__doc__)
        for key in ("bench","bios","rom","output"):
            cli.add_argument(key,type=Path)
        mode=cli.add_mutually_exclusive_group()
        mode.add_argument("--quick",action="store_true")
        mode.add_argument("--survey",action="store_true")
        main(**vars(cli.parse_args()))
