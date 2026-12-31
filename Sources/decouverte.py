"""M143. Le parchemin révèle la réserve et les dalles encore actives."""
exec(open("parchemins.py").read().split("for seed in")[0])
from passages import passage
name+='-secrets'
for seed in (1,11):
 if seed==11:
  tap(32);tap(128);tap(16)
  for _ in range(10):tap(1)
 tap(16);legacy_traps()
 edge,q,k=passage(seed,1,state()[44:56])
 step=(32 if q//32<15 else -32) if k==1 else (1 if q%32<15 else -1)
 center=q+5*step
 if seed==1:
  tap(9);tap(9);tap(128);tap(128)
  assert ram()[285]==2
 walk(state()[41]);tap(16)
 assert terrain()[center]==4
 old=ram()[285:287]
 print(seed,q,center,old)
 choose();tap(16)
 assert state()[17]&(1<<edge) and terrain()[center]==10
 assert ram()[166:168]==bytes((1,0)) and ram()[800:]==bytes([255])*32
 for j,cell in enumerate((166,494)):
  expected=2 if old[j]==2 else 1
  assert ram()[285+j]==expected and terrain()[cell]==(1 if expected==2 else 25)
 if seed==11:assert terrain().count(12)==6
 tap(32);go(12);snap('plan'+str(seed));tap(32)
 if 'ram' in sys.argv:op(4,28);op(8,29)
 else:save('ouvert');op(2,27);verify('ouvert')
 assert terrain()[center]==10 and state()[17]&(1<<edge)
 walk(center);tap(16)
 assert state()[18]&4
print('OK deux plans, dalles, réserve et coffre',frames,d.errors25())
