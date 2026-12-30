"""M103. Chambre derrière le passage, ouverture unique et restauration."""
exec(open("checks.py").read().split("if __name__==")[0])
from passages import passage
name+='-reserve'
monitor=True
for seed,n in ((4,3),(9,5)):
 for _ in range(n):tap(1)
 tap(16);checkmap()
 edge,q,k=passage(seed,1,state()[44:56])
 step=(32 if q//32<15 else -32) if k==1 else (1 if q%32<15 else -1)
 center=q+5*step
 assert center in (330,340,650,660)
 tap(9);tap(9)
 walk(q-3*k)
 assert terrain()[center]==4
 sound=[]
 for i in range(22):
  go(1,128 if i<3 else 0)
  if word(0x422):sound.append(word(0x422))
 print('message et son',state()[9],sound)
 assert 54 in sound
 assert terrain()[center]==10
 walk(center);go(12);snap('ferme'+str(seed))
 gold=state()[4];t=state()[14];normal=state()[18]
 tap(16)
 assert state()[14]==t+1 and state()[4]==gold+4 and state()[18]==normal|4
 assert terrain()[center]==11
 snap('ouvert'+str(seed))
 if 'ram' in sys.argv:op(4,28);walk(q);op(8,29)
 else:save('tresor');walk(q);op(2,27);verify('tresor')
 assert state()[1]==center and terrain()[center]==11
 tap(16)
 assert state()[14]==t+1 and state()[4]==gold+4
 walk(state()[23]);tap(16);assert state()[2]==2
 tap(16);assert state()[2]==1 and terrain()[center]==11
 print('coffre',seed,center,state()[18],state()[4])
 tap(32);tap(128);tap(16)
if 'ram' not in sys.argv:
 assert d.geo_savedata_load(2,b'M100-4.mcr')==1
 tap(32);go(22)
 assert ram()==Path('M100-4.ref').read_bytes() and ram()[169]==6
 edge,q,k=passage(4,1,state()[44:56])
 step=(32 if q//32<15 else -32) if k==1 else (1 if q%32<15 else -1)
 tap(9);tap(9);walk(q-3*k);tap(128)
 assert terrain()[q]==1 and terrain()[q+5*step]==4
 print('OK ancien passage sans réserve')
print('OK deux réserves, reprise, or unique',frames,d.errors25())
