"""M188. Bornes, plateau complet, plus long détour et raccourci maximal au 1."""
exec(open("lang170.py").read().split("base=word")[0])
from passages import passage
name+='-extremes188'
if 'ram' in sys.argv:change(1)
for target,length,gain in ((0,44,4),(65535,60,20),(641,39,-1),(53584,94,48),(56417,93,50)):
 tap(130)
 delta=(target-state()[8])%65536
 for i in range(5):
  assert word(0x4ec)==i+1
  assert str(10**i) in line(2),(i,line(2))
  for j in range(delta%10):tap(1)
  delta//=10
  if i<4:tap(4)
 assert state()[8]==target
 snap(str(target))
 tap(16);tap(16)
 checkmap()
 s=state()
 assert s[8]==target and len(paths(terrain(),s[1])[s[23]])==length
 if 'ram' in sys.argv:op(4,28);op(8,29)
 else:save(str(target));op(2,27);verify(str(target))
 checkmap()
 hidden=passage(target,1,state()[44:56])
 if hidden:
  edge,q,k=hidden
  tap(9);tap(9)
  p=paths(terrain(),s[1])
  walk(min((q-3*k,q+3*k),key=lambda x:len(p[x])))
  tap(128)
  assert word(0x4e2)==q
  assert len(paths(terrain(),s[1])[s[23]])==length-gain
 else:assert gain==-1
 print(target,length,gain)
 tap(32);tap(128);tap(16)
 assert state()[7]==4
print('OK cinq graines limites',frames,d.errors25())
