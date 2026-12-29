"""M8. Commandes port 1, lecture RAM et carte virtuelle propre au banc."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-armes'
monitor=True
for j in range(4):
 if j:tap(8)
 tap(16)
 s=state()
 assert meta(36)==j and meta(80)==meta(82)==0
 tap(32);tap(16);snap('vise'+str(j))
 assert state()[58]==7 and word(0x440)==0,state()
 tap(8);tap(4);tap(32)
 assert state()[58]==0 and state()[7]==1 and ram()[80:84]==bytes(4)
 tap(16);tap(16)
 assert state()[7]==0 and state()[14]==1,state()
 print('tir',j,state()[32:40],meta(80),meta(82))
 assert state()[36]==[3,0,1,6][j] and meta(80)==int(j!=3)
 assert meta(82)==(12 if j==1 else 0)
 op(4,28);before=ram()
 if j==1:
  save('mage')
  tap(32);tap(16);snap('vide')
  assert state()[58]==8 and state()[9]==115
  tap(32);tap(32)
  assert state()[14]==1
  for i in range(12):tap(128)
  assert not meta(80) and not meta(82)
  op(2,27);verify('mage')
  print('OK recharge, refus et carte')
 else:
  tap(32);tap(16);tap(16)
  assert state()[14]==2 and state()[36]==(4 if j==3 else 0),state()
  if j==3:
   for _ in range(2):tap(32);tap(16);tap(16)
   assert not state()[32] and meta(80)==0 and state()[14]==4
 op(8,29)
 assert ram()==before
 tap(32);tap(128);tap(16)
 assert state()[7]==4
assert d.geo_savedata_load(2,b'Yog.mcr')==1
tap(32);go(22)
assert state()[2]==25 and meta(80)==0
for _ in range(9):
 s=state()
 if s[32] and C.c_ubyte.from_address(w+0x3400+s[32]).value and abs((s[1]>>5)-(s[32]>>5))<=5:break
 tap(1)
print('yog',state()[1],state()[32:40])
tap(32);tap(16);snap('yog')
assert state()[58]==7
prev=state()
tap(16)
print('yog apres',state()[1],state()[32:40])
assert prev[36]-state()[36]==1 and state()[14]==prev[14]+1 and meta(80)==1
for n in range(7):
 if state()[3]<17:tap(64)
 tap(32);tap(16);assert state()[58]==7
 tap(16)
 assert state()[7]==0 and meta(80)==n+2,state()
s=state()
tap(32);tap(16);snap('epuise')
assert state()[58]==8 and state()[9]==116 and state()[14]==s[14]
print('OK armes',frames,deltas,d.errors25())
