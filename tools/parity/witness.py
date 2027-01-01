"""Extract controller-test witnesses from the full verified Java atlas and maps."""
import hashlib
from pathlib import Path
import struct
import sys
from atlas import HEADER, DEPTHS, DIGEST, MAP_DIGEST

SEEDS = (0,1,2,3,7,14197,19778,32768,36402,37857,43764,49671,53584,56009,57343,57932,58787,65535)


def main(atlas, maps):
    for path, digest in ((atlas,DIGEST),(maps,MAP_DIGEST)):
        with Path(path).open("rb") as f:
            if hashlib.file_digest(f,"sha256").hexdigest()!=digest:
                raise ValueError(f"{path}: complete verified trace required")
    print("seed\tdepth\tattempts\tentry\texit\trooms_sha256\tmap_sha256")
    with Path(atlas).open("rb") as rooms, Path(maps).open("rb") as tiles:
        for seed in range(max(SEEDS)+1):
            for depth in DEPTHS:
                head=rooms.read(16)
                s,d,a,_,_,n,m,*_=HEADER.unpack(head)
                assert (s,d)==(seed,depth)
                if seed not in SEEDS:
                    rooms.seek(14+5*n+4*m,1)
                    continue
                raw=head+rooms.read(14+5*n+4*m)
                tiles.seek((20*seed+DEPTHS.index(depth))*1030)
                data=tiles.read(1030)
                assert struct.unpack_from(">HH",data)==(seed,depth)
                print(seed,depth,a,data[6:].index(7),data[6:].index(8),
                      hashlib.sha256(raw).hexdigest(),hashlib.sha256(data).hexdigest(),sep="\t")


if __name__=="__main__":
    main(*sys.argv[1:])
