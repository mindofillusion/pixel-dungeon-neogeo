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
   start=m.index(7);end=m.index(8)
   before=paths(m,start)
   assert end in before
   for i in range(-2,3):
    p=q+i*k
    if m[p]==4:m[p]=1
   after=paths(m,start)
   assert set(before)<=set(after) and q in after
   assert all(m[q+i*k] not in (4,12) for i in range(-5,6))
   delta=len(before[end])-len(after[end])
   assert delta>=0
   direct+=delta>0
   best=max(best,delta)
   tests+=1
 print('OK',tests,'passages',empty,'plans deja complets',direct,'raccourcis vers la sortie, gain maximal',best)

