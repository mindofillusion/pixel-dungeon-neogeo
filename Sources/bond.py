"""M68. Saut depuis la sortie de l'arene du roi, sans ecriture directe."""
exec(open("armure.py").read().split("def royal(")[0])
name+='-bond'
assert d.geo_savedata_load(2,b'Roi0.mcr')==1
op(2,27)
logwhere('Depart')
assert state()[1]==335
def aim(k):
 go(24,32);go(6);tap(128);tap(8);tap(16);tap(k);go(6)
 assert state()[58]//10==9+[1,2,4,8].index(k)
t=state()[14];h=state()[3]
aim(4);snap('vise');tap(32);tap(32);tap(32);tap(32)
assert state()[7]==0 and state()[14]==t and state()[3]==h
aim(1);tap(16);go(5)
print('mur',state())
assert state()[9]==397 and state()[14]==t and state()[3]==h
aim(4);tap(16);go(5)
print('saut',state())
assert state()[1]==333 and state()[14]==t+1 and state()[3]==h-h//3
snap('pose')
save('pose')
tap(8);op(2,27);verify('pose')
for i in range(16):
 h=state()[3];t=state()[14]
 aim(4 if i%2==0 else 8);tap(16)
 print('seuil',h,state()[3],state()[1],state()[9])
 if h<3:
  assert state()[9]==398 and state()[3]==h and state()[14]==t
  break
 assert state()[14]==t+1
else:raise AssertionError('seuil non atteint')
print('OK bond',frames,deltas,d.errors25())

