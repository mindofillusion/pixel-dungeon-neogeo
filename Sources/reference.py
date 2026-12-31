"""Modèle hôte indépendant des décisions du générateur de M5."""
import collections
def make(seed,depth,modern=10,*,first_traps=False,bends=None,shapes=None,regional=None):
 if shapes is None:shapes=modern>=7
 if regional is None:regional=modern>=8
 if bends is None:bends=modern>=6
 r=0x49523638 ^ (0x4d320000|seed) ^ [0,2805748187,1945781809,3499430791,4066430537,3041712726,1401181199,4055616968,2415085441,774553914,3428989683,1788458156,147926629,2802362398,1161830871,3816266640,2175735113,535203586,3189639355,1549107828,4203543597,2563012070,922480543,3576916312,1936384785,295853258][depth-1]
 def rnd():
  nonlocal r
  r^=(r<<13)&0xffffffff
  r^=r>>17
  r^=(r<<5)&0xffffffff
  return r
 rnd();rnd()
 m=bytearray([4]*1024)
 cells=[165,175,185,485,495,505,805,815,825]
 for a in cells:
  s=rnd()
  style=(s>>4)&3
  if shapes and a not in (165,495,825) and style:
   rows=((3,5,7,7,7,5,3),(5,5,5,7,5,5,5),(0,7,7,7,7,7,0))[style-1]
   for y,width in enumerate(rows,-3):
    left=a+y*32-width//2
    m[left:left+width]=bytes([1])*width
   continue
  for y in range(-2-((s>>2)&1),3+((s>>3)&1)):
   for x in range(-2-(s&1),3+((s>>1)&1)):m[a+y*32+x]=1
 roots=[165,175,485,495,805,815,165,175,185,485,495,505]
 gates=[0]*12
 edges=[(0,1),(1,2),(3,4),(4,5),(6,7),(7,8),(0,3),(1,4),(2,5),(3,6),(4,7),(5,8)]
 order=list(range(12));groups=list(range(9))
 for i in range(11,0,-1):
  j=((rnd()&65535)*(i+1))>>16
  order[i],order[j]=order[j],order[i]
 loops=0
 region=min(4,(depth-1)//5)
 for i in reversed(order):
  a,b=(groups[k] for k in edges[i])
  if a==b:
   draw=rnd()
   if regional and region:
    if loops>=3 or (draw&7)>=(0,1,4,6,0)[region]:continue
    loops+=1
   elif draw&3:continue
  else:groups=[a if k==b else k for k in groups]
  q=roots[i];k=1 if i<6 else 32
  bend=(0,1,-1,0)[(r>>i)&3]*(32 if k==1 else 1) if bends else 0
  for j in range(1,10):
   if j<=3 or j>=7:m[q+k*j]=1
   if 3<=j<=7:m[q+k*j+bend]=5 if j==5 else 1
  gates[i]=q+5*k+bend
 for a in cells:
  s=rnd(); q=a-66+3*bool(s&2)+96*bool(s&4)
  for j in ([0,1,32,33] if s&8 else [0,1,32]):m[q+j]=9 if s&1 else 2
 up,down=(165,825) if depth%2 else (825,165)
 s=rnd();down+=(-1 if s&1 else 1)+(32 if s&2 else 0)
 m[up]=7;m[down]=8
 s=rnd();ch=[up+34-4*bool(s&16),493+4*bool(s&32)]
 for i in ch:m[i]=10
 mobs=[up-31,495,815 if rnd()&4 else 175,505 if depth!=1 else 0]
 if depth==26:
  m=bytearray([4]*1024)
  for y in range(1,8):
   for x in range(1,8):m[y*32+x]=9 if x in (1,7) or y in (1,7) else 1
  m[228]=7;m[132]=28;m[131]=m[133]=12
  return m,[0,0],[0]*4,[0]*12
 if depth%5==0:
  m=bytearray([4]*1024)
  for y in range(9,22):m[32*y+6:32*y+25]=bytes([1]*19)
  off=2 if rnd()&8 else 0
  for x in (393,403,585,595):m[x+off]=4
  for x in (460,492,524):m[x+off:x+off+4]=bytes([9]*4)
  m[655]=7;m[335]=8;m[652]=m[338]=10
  return m,[652,338],[463,0,0,0],[0]*12
 if depth in (6,11,16,21):m[up-1]=27
 if depth==21:mobs=[0]*4
 elif depth>1 or first_traps:m[up+1]=m[494]=24
 if depth in (3,4,8,9,13,14,18,19,23,24) and depth%5==3+((seed>>(depth//5))&1):mobs[3]=0
 if depth in (3,8,13,18,23):m[up+32]=32
 if depth==2:m[824]=3
 if depth in (2,7,12,17,22):
  q=[175,485,505,815][((seed^(seed>>8))+depth//5)%4]-33
  for i in (-33,-32,-1):m[q+i]=9
  m[q]=15
 if depth%5==4:
  m[431]=37
  m[837 if (seed>>((depth-1)//5))&1 else 153]=36
 if depth==17:m[164]=40
 if depth==12:m[824]=38
 if depth==7:m[164]=33;m[527]=34+(seed&1)
 if modern and depth!=21:
  motifs=((9,9,4,9),(4,4,1,1),(4,2,4,2),(4,4,4,4),(4,4,4,9))
  motif=motifs[(depth-1)//5]
  rot=(seed^(seed>>8)^depth)&3
  for room in (175,185,485,505,805,815):
   for j,delta in enumerate((-33,-31,33,31)):
    if m[room+delta]==1:m[room+delta]=motif[(rot+j)%4]
   rot=(rot+1)%4
 if modern>=2 and depth!=21:
  style=(seed^(seed>>8)^depth)&3
  if style in (1,2):
   for room in (175,185,485,505,805,815):
    for delta in (-66,-65,-63,-62,62,63,65,66):
     if m[room+delta]==1:m[room+delta]=9 if style==1 else 2
 if modern>=3 and depth in (3,8,13,18,23):
  spot=805 if seed>>((depth-1)//5)&1 else 185
  m[spot]=41
  for delta in (-34,-30,-2,2,30,34,-32,32):
   if m[spot+delta]==1:m[spot+delta]=2
 if modern>=4 and depth in (4,9,14,19,24):
  m[185 if seed>>((depth-1)//5)&1 else 805]=42
 if modern>=5 and depth in (22,23,24):m[up-1]=43
 return m,ch,mobs,gates
moves={1:-32,2:32,4:-1,8:1}
def paths(m,source):
 todo=collections.deque([source]);seen={source:[]}
 while todo:
  p=todo.popleft()
  for key,step in moves.items():
   j=p+step
   if m[j] not in (4,12) and j not in seen:
    seen[j]=seen[p]+[key];todo.append(j)
 return seen
if __name__=='__main__':
 import hashlib
 hashes=set();topologies=set();distances=[]
 for seed in range(1,1025):
  for d in range(1,27):
   m,ch,mobs,gates=make(seed,d)
   reachable=paths(m,m.index(7))
   assert len(reachable)==sum(v not in (4,12) for v in m)
   if d==26:
    assert 132 in reachable;continue
   for pos in ch+[x for x in mobs if x]+[m.index(8)]:assert pos in reachable
   if d%5==4:assert m.count(36)==m.count(37)==1 and m.index(36) in reachable and 431 in reachable
   assert not set(ch)&set(mobs)
   distances.append(len(reachable[m.index(8)]))
   hashes.add(hashlib.sha256(m).digest());topologies.add(tuple(gates))
 print('Plans',len(hashes),'topologies',len(topologies),'distances',min(distances),max(distances))
