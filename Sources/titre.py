"""M85. Choix du heros, graine et entree en jeu."""
exec(open("guide.py").read().split("tap(16)")[0])
name=name.replace('-guide','-titre')
base=word(0x4000)
seed=state()[8]
for i in range(5):
 j=i%4
 assert state()[7]==4 and state()[60]==j and word(0x4000)==base+j*273,(state(),base,word(0x4000))
 snap(str(i))
 tap(8)
tap(4);tap(4)
assert state()[60]==3
tap(1);assert state()[8]==(seed+1)&65535
tap(2);assert state()[8]==seed
tap(128);assert state()[61]==1
tap(128);assert state()[61]==0
tap(16);go(20)
assert state()[7]==0 and meta(36)==3 and d.errors25()==0,(state(),meta(36))
print('OK titre',base,seed,frames,deltas)

