"""M100. Comparaison des plans 5 et 6, sans cœur ni BIOS."""
from reference import make,paths
import collections
diff=collections.Counter()
length=collections.Counter()
for seed in [*range(1024),65534,65535]:
 for level in range(1,27):
  m0,c0,r0,g0=make(seed,level,5)
  m,c,r,g=make(seed,level,6)
  assert (c,r)==(c0,r0)
  assert list(map(bool,g))==list(map(bool,g0))
  if level%5==0 or level==26:
   assert m0==m and g0==g
   continue
  changed=0
  for i,(before,after) in enumerate(zip(g0,g)):
   if before==after:continue
   assert abs(before-after)==(32 if i<6 else 1)
   assert m[after]==5 and m[before]==4 and m0[before]==5
   changed+=1
  assert bool(changed)==(m0!=m)
  diff[changed]+=1
  a,b=m.index(7),m.index(8)
  path=paths(m,a)
  assert len(path)==sum(t not in (4,12) for t in m)
  length[len(path[b])-len(paths(m0,a)[b])]+=1
print('étages ordinaires',sum(diff.values()),'portes déplacées',sum(k*v for k,v in diff.items()),'par plan',sorted(diff.items()))
print('variation du plus court chemin',sorted(length.items()))
