"""M25. Invariants de la liaison supplementaire et mesure du detour evite."""
from reference import make,paths
def passage(seed,depth,gates):
 if depth%5==0 or depth in (21,26):return
 start=((seed+depth)&65535)%12
 for i in range(12):
  edge=(start+i)%12
  if not gates[edge]:
   a=[165,175,485,495,805,815,165,175,185,485,495,505][edge]
   step=1 if edge<6 else 32
   return edge,a+step*5,step
if __name__=='__main__':
 tests=empty=direct=best=0
 for seed in list(range(1,257))+[0,65534,65535]:
  for depth in range(1,27):
   m,ch,mobs,gates=make(seed,depth)
   hidden=passage(seed,depth,gates)
   if not hidden:
    if depth%5 and depth not in (21,26):
     assert all(gates)
     empty+=1
    continue
   edge,q,k=hidden
   assert not gates[edge] and m[q]==4
   step=(32 if q//32<15 else -32) if k==1 else (1 if q%32<15 else -1)
   center=q+5*step
   chamber={center+dy*32+dx for dy in (-1,0,1) for dx in (-1,0,1)}
   annex=chamber|{q+step*j for j in (1,2,3)}
   assert len(annex)==12 and all(m[x]==4 for x in annex)
   assert not annex.intersection(ch+mobs+gates)
   start=m.index(7);end=m.index(8)
   before=paths(m,start)
   assert end in before
   for i in range(-2,3):
    p=q+i*k
    if m[p]==4:m[p]=1
   for x in annex:m[x]=1
   m[center]=10
   for corner in (-33,-31,31,33):m[center+corner]=(1,1,4,9)[(seed+depth)&3]
   if (seed+depth)&3==0:
    for j in range(2,5):
     t=q+step*j
     m[t]=44 if k==1 else 45
     for side in (-k,k):
      assert t+side in chamber or m[t+side]==4
      m[t+side]=12
   after=paths(m,start)
   assert all((x in after)==(m[x] not in (4,12)) for x in annex) and len(after[center])==len(after[q])+5
   assert set(before)<=set(after) and q in after
   assert all(m[q+i*k] not in (4,12) for i in range(-5,6))
   delta=len(before[end])-len(after[end])
   assert delta>=0
   direct+=delta>0
   best=max(best,delta)
   tests+=1
 print('OK',tests,'passages',empty,'plans deja complets',direct,'raccourcis vers la sortie, gain maximal',best)

