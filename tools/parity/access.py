"""Bounds on the entrance, exit and shop constraints of RegularLevel.build."""
from collections import Counter
import math
from pathlib import Path
import sys
import hashlib
from partition import DIGEST, HEADER


def far(adj, origin, distance, excluded=-1):
    """Mask of vertices reachable in >= distance steps using unit-cost edges."""
    start = 1 << origin
    todo = [origin]
    seen = start | (0 if excluded < 0 else 1 << excluded)
    answer = 0
    depth = 0
    while todo:
        layer = []
        for vertex in todo:
            for n in adj[vertex]:
                b = 1 << n
                if seen & b:
                    continue
                seen |= b
                if depth+1 >= distance:
                    answer |= b
                layer.append(n)
        depth += 1
        todo = layer
    return answer


def feasible(rectangles, adj):
    # RegularLevel.build uses geometric spans, not the number of floor cells.
    spans = [(r-l,b-t) for l,t,r,b in rectangles]
    rooms = [k for k,(w,h) in enumerate(spans) if w>=4 and h>=4]
    shops = {k for k,(w,h) in enumerate(spans) if w>=5 and h>=5}
    minimum = math.isqrt(len(adj))
    targets = sum(1 << r for r in rooms)
    pairs = shop_pairs = 0
    for start in rooms:
        valid = targets & far(adj,start,minimum)
        pairs += valid.bit_count()
        if not valid:
            continue
        # A prospective shop must touch the entrance and be usable as a leaf.
        # The exit must stay reachable when that leaf is removed.
        possible = 0
        for neighbor in adj[start]:
            if neighbor in shops:
                possible |= valid & far(adj,start,minimum,neighbor)
                if possible == valid:
                    break
        shop_pairs += possible.bit_count()
    return len(rooms),pairs,shop_pairs


def main(trace):
    data = Path(trace).read_bytes()
    if hashlib.sha256(data).hexdigest()!=DIGEST:
        raise ValueError("Wrong partition trace")
    pos = 0
    for minimum in (7,6):
        result = Counter()
        for expected in range(65536):
            m, seed, rng, count, links = HEADER.unpack_from(data,pos)
            assert m == minimum and seed == expected
            pos += HEADER.size
            rooms = [tuple(data[p:p+4]) for p in range(pos,pos+count*4,4)]
            pos += count*4
            adj = [[] for _ in rooms]
            for _ in range(links):
                a,b = data[pos:pos+2]
                adj[a].append(b)
                adj[b].append(a)
                pos += 2
            n,pairs,shops = feasible(rooms,adj)
            assert 0<=shops<=pairs<=n*(n-1)
            for name,value in (("candidates",n),("ordered pairs",pairs),("shop pairs",shops)):
                result[name,"sum"]+=value
                if value==0:
                    result[name,"none"]+=1
                if seed==0 or value<result[name,"min"]:
                    result[name,"min"]=value
                    result[name,"witness"]=seed
                result[name,"max"]=max(result[name,"max"],value)
        for name in ("candidates","ordered pairs","shop pairs"):
            print(minimum,name,"min",result[name,"min"],"seed",result[name,"witness"],
                  "mean",result[name,"sum"]/65536,"max",result[name,"max"],
                  "none",result[name,"none"],flush=True)
    assert pos==len(data)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main(sys.argv[1])
