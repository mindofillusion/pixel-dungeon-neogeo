"""M21. Deux missions, achat impossible du meme rang, annulation et reprise."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-fantome'
monitor=True
for i in range(2):
 if i:tap(1)
 tap(16);tap(16)
 walk(state()[40]);tap(16)
 walk(state()[23]);tap(16)
 assert state()[2]==2 and state()[8]==i+1
 checkmap()
 snap('entree'+str(i));walk(824);snap('approche'+str(i))
 tap(16)
 assert ram()[127]==1 and state()[9]==204+i,state()
 snap('mission'+str(i))
 save('quete');op(2,27);verify('quete')
 if not i:
  assert terrain()[528]==30
  walk(528);snap('rose');tap(16)
  assert terrain()[528]==1 and ram()[127]==2
 else:
  for j in range(8):
   rat=next((x for x in state()[32:36] if x),None)
   if not rat:break
   walk(rat)
  assert state()[19]==15
 walk(824)
 tap(16)
 assert state()[58]==20,state()
 tap(8);assert state()[58]==21
 tap(32)
 assert state()[58]==0 and terrain()[824]==3
 save('pret');op(2,27);verify('pret')
 tap(16)
 if i:tap(8)
 snap('choix'+str(i))
 before=state()[14];tap(16)
 assert state()[14]==before+1 and ram()[127]==3+i and meta(102+2*i)==1
 assert terrain()[824]==1
 save('cadeau');op(2,27);verify('cadeau')
 assert terrain()[824]==1 and terrain()[528]!=30
 tap(16);assert meta(102+2*i)==1
 tap(32);tap(64);tap(4);tap(16)
 assert meta(102)+meta(104)==2
 tap(32);tap(64);tap(4);tap(16)
 assert state()[9]==166 and meta(102)+meta(104)==2
 print('OK mission',i,ram()[127],meta(102),meta(104))
 tap(32);tap(128);tap(16)
print('OK deux quetes et relecture',frames,d.errors25())

