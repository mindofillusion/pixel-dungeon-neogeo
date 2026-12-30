"""M129. Le charme bloque le tir et fait manquer un coup de contact."""
exec(open("entrave.py").read().split("for level,file,effect")[0])
name+='-riposte'
for level,file,off in ((16,'15-DM300',116),(23,'Cite',118)):
 assert d.geo_savedata_load(2,(file+'.mcr').encode())==1
 op(2,27)
 if state()[32] and state()[2]%5==0:fight()
 while state()[2]<level:walk(state()[23]);tap(16)
 for i in range(5):
  if meta(off):break
  tap(128)
 assert meta(off)==2
 save('frappe')
 for trial in range(2):
  if trial:op(2,27);verify('frappe')
  s=state()
  if level==23:
   before=ram()
   tap(32);tap(16);tap(16)
   print('refus',state()[58],state()[9],read128())
   assert state()[58]==8 and state()[9]==193 and before==ram()
   tap(32);tap(32)
  tap(9)
  print(level,s[36],state()[36],s[14],state()[14],meta(off))
  assert state()[14]==s[14]+1 and meta(off)==1
  if level==23:assert state()[36]==s[36]
  else:
   dealt=4+(s[14]&1)+int(meta(36)==0)+meta(114)
   assert s[36]-state()[36]==dealt,(dealt,state())
  snap('attaque'+str(level))
print('OK deux effets au contact',frames,d.errors25())
