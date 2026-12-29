"""M25. Observer puis franchir deux passages par les seules commandes du port 1."""
exec(open("checks.py").read().split("if __name__==")[0])
from passages import passage
name+='-secret'
monitor=True
for seed,n in ((4,3),(9,5)):
 for _ in range(n):tap(1)
 tap(16)
 assert state()[8]==seed
 checkmap()
 edge,q,k=passage(seed,1,state()[44:56])
 assert word(0x45a)==q and word(0x45c)==edge and word(0x45e)==k
 tap(9);tap(9)
 walk(q-3*k)
 snap('indice'+str(seed))
 row=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 assert 'COURANT' in row,row
 old=terrain()
 assert old[q]==4
 save('mur')
 t=state()[14];tap(128)
 assert state()[14]==t+1 and state()[17]&(1<<edge)
 assert not word(0x45a)
 snap('ouvert'+str(seed))
 for x in range(-2,3):
  v=old[q+x*k]
  assert terrain()[q+x*k]==(1 if v==4 else v)
 walk(q);save('milieu')
 walk(q+3*k)
 op(2,27);verify('milieu')
 assert state()[1]==q and terrain()[q]==1
 walk(state()[23]);tap(16)
 assert state()[2]==2
 tap(16)
 assert state()[2]==1 and terrain()[q]==1 and not word(0x45a)
 loadcard('mur');op(2,27);verify('mur')
 assert terrain()[q]==4 and word(0x45a)==q
 print('OK secret',seed,edge,q,k)
 tap(32);tap(128);tap(16)
print('OK deux axes et reprise',frames,d.errors25())

