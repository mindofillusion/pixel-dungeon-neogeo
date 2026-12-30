"""Audit du modèle Python du plan 10 sur les 65536 graines, sans émulation."""
from multiprocessing import Pool
from collections import Counter
from reference import make
from passages import passage

def distances(m,start):
    dist=[-1]*1024
    dist[start]=0
    queue=[start]
    for p in queue:
        for x in (p-32,p+32,p-1,p+1):
            if dist[x]<0 and m[x] not in (4,12):
                dist[x]=dist[p]+1
                queue.append(x)
    assert len(queue)==1024-m.count(4)-m.count(12)
    return dist

def audit(seed,d):
    m,ch,mobs,gates=make(seed,d)
    start=m.index(7)
    end=m.index(8) if d!=26 else 132
    before=distances(m,start)
    assert before[end]>0
    assert all(before[x]>0 for x in ch+mobs+gates if x)
    if d==26:assert m[end]==28
    else:
        assert all(m[x]==10 for x in ch)
        assert not set(ch)&set(mobs)
    if d%5==4:assert m.count(36)==m.count(37)==1
    hidden=passage(seed,d,gates)
    if not hidden:return before[end],-1
    edge,q,k=hidden
    step=(32 if q//32<15 else -32) if k==1 else (1 if q%32<15 else -1)
    center=q+5*step
    assert m[q]==4
    for j in range(-2,3):
        x=q+j*k
        if m[x]==4:m[x]=1
    assert all(m[q+j*k] not in (4,12) for j in range(-5,6))
    for x in [center+dy*32+dx for dy in (-1,0,1) for dx in (-1,0,1)]+[q+j*step for j in range(1,4)]:
        assert m[x]==4
        m[x]=1
    m[center]=10
    style=(seed+d)&3
    for corner in (-33,-31,31,33):m[center+corner]=(1,1,4,9)[style]
    if not style:
        for j in range(2,5):
            x=q+j*step
            m[x]=44 if k==1 else 45
            for y in (x-k,x+k):
                assert before[y]<0
                m[y]=12
    after=distances(m,start)
    assert after[center]==after[q]+5 and 0<after[end]<=before[end]
    return before[end],before[end]-after[end]

def block(first):
    counts=Counter()
    routes=[]
    for seed in range(first,first+512):
        length=shortest=0
        for d in range(1,27):
            try:
                steps,gain=audit(seed,d)
                counts[(d,steps,gain)]+=1
                length+=steps
                shortest+=steps-max(0,gain)
            except Exception as exc:raise RuntimeError((seed,d)) from exc
        routes.append((length,shortest,seed))
    return counts,routes

if __name__=='__main__':
    assert __debug__
    counts=Counter()
    routes=[]
    with Pool(6) as pool:
        for c,group in pool.imap_unordered(block,range(0,65536,512)):
            counts.update(c)
            routes.extend(group)
    print('depth plans min mean max hidden shortcuts best')
    for d in range(1,27):
        rows=[(length,gain,n) for (level,length,gain),n in counts.items() if level==d]
        total=sum(n for l,g,n in rows)
        assert total==65536
        print(d,total,min(l for l,g,n in rows),round(sum(l*n for l,g,n in rows)/total,2),
              max(l for l,g,n in rows),sum(n for l,g,n in rows if g>=0),sum(n for l,g,n in rows if g>0),max(0,max(g for l,g,n in rows)))
    routes.sort()
    print('steps without and with hidden passages, seed')
    for index in (0,655,16384,32768,49152,64880,65535):print(index,*routes[index])
    print('greatest reduction',max((l-s,l,s,seed) for l,s,seed in routes))
    print('shortcuts',sum(n for (d,l,g),n in counts.items() if g>0))
    print('OK',sum(counts.values()),'plans',sum(n for (d,l,g),n in counts.items() if g>=0),'passages')
