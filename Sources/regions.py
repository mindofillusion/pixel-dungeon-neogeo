"""M102. Mesure des cycles et des longueurs de trajet, modèle Python."""
from reference import make,paths
from collections import Counter
from statistics import mean
for region in range(5):
 loops=Counter()
 before=[];after=[];different=0
 for seed in (*range(512),65534,65535):
  for level in range(region*5+1,region*5+5):
   old,c0,r0,g0=make(seed,level,7)
   new,c,r,g=make(seed,level,8)
   assert (c,r)==(c0,r0) and old.index(8)==new.index(8)
   assert all(a==b for a,b in zip(g0,g) if a and b)
   if not region:assert old==new
   if old!=new:different+=1
   extra=sum(bool(x) for x in g)-8
   assert 0<=extra<=(3 if region else 4)
   if region==4:assert extra==0
   loops[extra]+=1
   for m,store in ((old,before),(new,after)):
    p=paths(m,m.index(7))
    assert len(p)==sum(t not in (4,12) for t in m)
    store.append(len(p[m.index(8)]))
 print(region,'plans modifiés',different,'cycles',sorted(loops.items()),'longueurs moyennes',round(mean(before),2),round(mean(after),2))
