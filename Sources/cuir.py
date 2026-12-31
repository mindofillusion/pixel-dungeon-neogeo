"""M132. Cuir et plaque. Le choix reste indépendant de l'arme."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-cuir'
def arm():
 tap(32);tap(64);tap(8);tap(64)
 print('choix',state()[58],line(0x701b),line())
 assert state()[58]==204+ram()[277] and 'PORTEE' in line()
 assert 'MELEE   0 A 02 PV BLOQ.' in line(0x701b)
arm();tap(8);tap(16)
assert 'FERME' in line()
cancel()
walk(state()[40]);tap(16)
enter();tap(8);equip(1)
walk(state()[23]);tap(16)
assert state()[2]==2
for i in (40,41):
 walk(state()[i]);tap(16)
walk(state()[23])
save('palier')
for index,title in enumerate(('ARMURE','CUIR','PLAQUE')):
 if index:op(2,27);verify('palier')
 if index:
  arm();tap(8 if index==1 else 4)
  assert 'EQUIPER' in line()
  assert ('MELEE   0 A %02d PV BLOQ.'%(4 if index==1 else 10)) in line(0x701b)
  tap(16)
  assert ram()[277]==index
  op(4,28);op(8,29)
  assert ram()[277]==index
 tap(32);go(12)
 r=''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x),1)[0]) for x in range(16))
 print(r)
 assert title in r and 'DAGUE' in r
 snap(title)
 tap(32);tap(16)
 assert state()[2]==3 and ram()[277]==index and ram()[276]==1
 s=state()
 a=(meta(78)*25173+13849)&65535
 b=(a*25173+13849)&65535
 raw=2+((a>>8)&1)
 tier=(3 if meta(176) else 1,2,5)[index]
 dmg=max(0,raw-((b*(1+tier*(2+meta(104))))>>16))
 regen=int((s[14]+1)%10==0 and s[3]<word(0x448) and meta(86)<36)
 tap(128)
 print(title,s[3],state()[3],raw,dmg,regen,meta(214))
 assert word(0x2a6)==b
 assert state()[3]==s[3]+regen-dmg,state()
print('OK deux protections et arme',frames,d.errors25())
