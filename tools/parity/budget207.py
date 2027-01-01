"""Bounds from the complete atlas, not estimates of Android save sizes."""
from collections import Counter
import hashlib
from pathlib import Path
import struct
import sys
from atlas import DEPTHS, DIGEST, HEADER, MAP_DIGEST
from network import HEADER as NET, DIGEST as NET_SHA


def verified(path, digest):
    f=Path(path).open("rb")
    if hashlib.file_digest(f,"sha256").hexdigest()!=digest:
        f.close()
        raise ValueError(f"{path}: wrong trace")
    f.seek(0)
    return f


def graph(path):
    with verified(path,NET_SHA) as f:
        for minimum in (7,6):
            states=[]
            for expected in range(65536):
                m,s,r,n,e,k,entry,exit_,shop,code=NET.unpack(f.read(16))
                assert m==minimum and s==expected and code in (0,1,2)
                assert (code==2)==(shop!=255) and (code==0)==(e==0)
                states.append((r,code,k))
                f.seek(n*4+e*2,1)
            for needed in (1,2):
                counts=Counter()
                for seed in range(65536):
                    seen=set()
                    cur=seed
                    while states[cur][1]<needed:
                        if cur in seen:
                            raise ValueError(f"Retry cycle at {minimum} {seed} {cur}")
                        seen.add(cur)
                        cur=states[cur][0]
                    counts[len(seen)+1]+=1
                print("graph",minimum,"shop",needed==2,"first",counts[1],"max",max(counts),
                      "max_draws",max(x[2] for x in states))


def analyze(roles, geometry):
    stats={d:Counter() for d in DEPTHS}
    peak=Counter()
    witness={}
    kinds=Counter()
    def maximum(key,value):
        if value>peak[key]:
            peak[key]=value
            witness[key]=(seed,depth)
    with verified(roles,DIGEST) as f,verified(geometry,MAP_DIGEST) as g:
        for seed in range(65536):
            total=Counter()
            incoming=0
            for depth in DEPTHS:
                r=stats[depth]
                s,d,a,b,z,n,m,i,j,t,w=HEADER.unpack(f.read(16))
                assert (s,d)==(seed,depth) and 1<=a<=59 and 8<=n<=100 and m<=3*n-6
                assert sorted(f.read(14))==list(range(8,22))
                types=f.read(5*n)[4::5]
                edges=f.read(4*m)
                assert types[i]==1 and types[j]==2 and types.count(1)==types.count(2)==1
                assert all(k<=21 for k in types)
                assert (t!=255)==(d in (6,11,16,21))
                assert (types.count(3)==1 and types[t]==3) if t!=255 else 3 not in types
                assert (types.count(4)>=4 if d!=21 else 6 in types)
                assert (9 in types)==bool(w) and (not w or d%5!=4)
                assert not (7 in types and not incoming)
                assert len(set(zip(edges[2::4],edges[3::4])))==m
                rec=g.read(1030)
                assert struct.unpack_from(">HH",rec)==(s,d)
                door=rec.count(b"\x05",6)
                assert door<=m
                special=sum(k>=7 for k in types)
                active=n-types.count(0)
                kinds.update(types)
                for key,value in (("attempts_to_accept",a),("rectangles",n),("active_rooms",active),
                                  ("links",m),("doors",door),("special",special)):
                    maximum(key,value)
                    total[key]+=value
                r["attempts"]+=a
                if a>r["max"]:
                    r["max"],r["seed"]=a,seed
                r["weak"]+=w
                r["pit"]+=int(7 in types)
                r["missed"]+=int(incoming and 7 not in types)
                r["doors"]+=door
                incoming=w
            depth=0
            for name,value in total.items():
                maximum("campaign_"+name,value)
        assert not f.read(1) and not g.read(1)
    print("depth\tattempts\tmax_attempts\tfirst_max_seed\tweak\tpit\tunused_pit_requests\tdoors")
    for d,r in stats.items():
        print(d,*(r[k] for k in ("attempts","max","seed","weak","pit","missed","doors")),sep="\t")
    for name,value in sorted(peak.items()):
        print(name,value,"seed",witness[name][0],"depth",witness[name][1])
    print("room_types",sorted(kinds.items()))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    if len(sys.argv)!=4:
        raise SystemExit("usage: budget207.py networks.bin atlas.bin fullmap.bin")
    graph(sys.argv[1])
    analyze(*sys.argv[2:])
