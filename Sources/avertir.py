"""M124. Fiches dynamiques et entrave après la première riposte."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-avertir'
monitor=True
tap(16)
def see(label):
 before=ram()
 tap(32);tap(16);tap(64)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(line,meta(120))
 assert state()[58]==11 and label in line,(line,state())
 snap(label.split()[0])
 tap(32);tap(32)
 assert ram()==before
for level,file in ((5,'05-Goo'),(15,'15-DM300')):
 assert d.geo_savedata_load(2,(file+'.mcr').encode())==1
 op(2,27)
 assert state()[2]==level
 if state()[32]:fight()
 walk(state()[23]);tap(16)
 assert state()[2]==level+1
 if level==5:
  see('ECLATS A VOTRE PORTEE')
 else:
  see('ENTRAVE PRETE')
  for i in range(4):
   tap(128)
   if meta(120):break
  assert meta(120)==8,state()
  see('ENTRAVE EN RECHARGE')
  op(4,28);op(8,29)
  see('ENTRAVE EN RECHARGE')
print('OK avertissements',frames,d.errors25())
