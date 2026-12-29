"""M70. Saut depuis la sortie de l'arene du roi, sans ecriture directe."""
exec(open("armure.py").read().split("def royal(")[0])
name+='-fumee'
assert d.geo_savedata_load(2,b'Roi2.mcr')==1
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
assert state()[9]==410 and state()[14]==t and state()[3]==h
aim(4);tap(16);go(5)
print('saut',state())
assert state()[1]==332 and state()[14]==t+1 and state()[3]==h-h//3
snap('pose')
save('pose')
tap(8);op(2,27);verify('pose')
print('OK fumee',frames,deltas,d.errors25())
