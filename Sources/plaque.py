"""M134. Vérifier le dard de puissance cinq avec les trois tenues."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-plaque'
for index in (0,1,2):
 assert d.geo_savedata_load(2,b'Cite.mcr')==1
 op(2,27)
 assert ram()[301]&3==3 and ram()[277]==0
 if index:
  tap(32);tap(64);tap(8);tap(64);tap(8 if index==1 else 4);tap(16)
  assert ram()[277]==index
 while state()[2]<23:
  walk(state()[23]);tap(16)
 walk(134);walk(165)
 for i in range(6):
  if not meta(122) and not meta(124):break
  tap(128)
 while state()[3]<word(0x448) and state()[6]:tap(64)
 for _ in range(120):
  if meta(46):break
  tap(paths(terrain(),state()[1])[495][0])
 assert meta(46)==state()[1] and not meta(214)
 save('tenue');op(2,27);verify('tenue')
 assert ram()[277]==index
 s=state()
 raw=5+(0,1,-1)[index]
 damage=max(1,raw-meta(104)-2*int(ram()[190]==47))
 regen=int((s[14]+1)%10==0 and s[3]<word(0x448) and meta(86)<36)
 before=ram()
 go(30)
 print('risque',line())
 assert 'DARD %02d PV'%damage in line() and before==ram()
 snap('risque'+str(index))
 tap(128)
 print(index,s[3],state()[3],damage,regen)
 assert state()[9]==346 and state()[3]==s[3]+regen-damage,state()
 snap('dard'+str(index))
print('OK dard et armure',frames,d.errors25())
