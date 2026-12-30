"""M128. Le décompte survit à la lecture de carte et au temps réel."""
exec(open("avertir.py").read().split("for level,file")[0])
name+='-entrave'
def read128():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
for level,file,effect,off in ((16,'15-DM300','DESARME',116),(23,'Cite','CHARME',118)):
 assert d.geo_savedata_load(2,(file+'.mcr').encode())==1
 op(2,27)
 if state()[32] and state()[2]%5==0:fight()
 while state()[2]<level:walk(state()[23]);tap(16)
 for i in range(5):
  if meta(off):break
  tap(128)
 assert meta(off)==2,(off,state())
 save('effet')
 for trial in range(2):
  if trial:op(2,27);verify('effet')
  before=ram()
  go(120)
  print(level,read128())
  assert before==ram() and effect in read128() and '2 TOURS' in read128()
  snap(effect)
  if level==23:
   tap(32);tap(16)
   print(read128())
   assert 'TIR BLOQUE' in read128()
   tap(32);tap(32)
   assert before==ram()
  tap(128);go(12)
  assert meta(off)==1 and '1 TOUR ' in read128(),(state(),read128())
  op(4,28);op(8,29)
  assert meta(off)==1 and effect in read128()
  tap(128);go(12)
  assert not meta(off) and effect not in read128(),(state(),read128())
print('OK deux entraves',frames,d.errors25())
