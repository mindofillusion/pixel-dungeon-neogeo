"""M24. Parcours actif. Guerrier, graine 1, mission, tome, puits et mimiques."""
src=open('checks.py').read().split('if __name__==')[0]
src=src.replace('  walk(state()[23])','  extras(level)\n  walk(state()[23])')
src=src.replace('==level//5+1','==level//5+1+int(level>2)')
src=src.replace('  if level%5==0:', '  if level==17 and detours:contract60()\n  if level%5==0:',1)
src=src.replace('  if skill and level==22:', '  if level==4 and detours:root84()\n  if skill and level==22:')
exec(src)
detours='detours' in sys.argv
name+='-detours' if detours else '-voyage'
monitor=True
film48='film48' in sys.argv
def reel(label,hold=0):pass
if film48:
 assert aes and detours
 exec(open('film48.py').read())
def journal60(label):
 old=ram();t=state()[14]
 go(24,32);go(6);tap(128);go(4)
 assert 50<=state()[58]<58
 snap('missions'+label);reel('missions'+label,78)
 tap(8);go(4)
 assert 60<=state()[58]<68
 snap('bonus'+label);reel('bonus'+label,78)
 tap(32);tap(32);tap(32)
 assert state()[14]==t and state()[7]==0 and old==ram()
def contract60():
 assert state()[2]==17 and not state()[19]&15
 tap(4);tap(16)
 assert ram()[191]==3
 journal60('debut')
 for _ in range(220):
  s=state()
  if (s[19]&15).bit_count()>=3:break
  assert s[3]>0 and not s[7]
  if s[3]<24 and s[6]:tap(64);continue
  p=paths(terrain(),s[1])
  tap(min((p[m] for m in s[32:36] if m),key=len)[0])
 else:raise AssertionError(state())
 walk(164);save('jetons');op(2,27);verify('jetons')
 tap(16);assert state()[58]==30
 sale='maille' in sys.argv
 if sale:tap(8)
 snap('contrat');reel('contrat',94)
 gold=state()[4]
 tap(16)
 assert ram()[191]==131 and terrain()[164]==1 and state()[4]==gold+40*sale
 journal60('regle')
 if not sale:
  assert ram()[189]==3
  walk(state()[22]);tap(16)
  assert state()[2]==16
  walk(824);tap(16);tap(128)
  assert state()[58]==32
  gold=state()[4]
  prompt=''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
  assert '30 OR' in prompt,prompt
  snap('purifier');reel('purifier',72);tap(16)
  assert state()[4]==gold-30 and ram()[189]==4
  walk(state()[23]);tap(16)
  assert state()[2]==17 and terrain()[164]==1
  journal60('pur')
 print('DIABLOTIN',sale,ram()[191],ram()[189],state()[4])
def root84():
 assert ram()[63]==1 and state()[1]==825
 if state()[3]<18:tap(64)
 tap(32);tap(64);tap(1);tap(128);tap(4)
 snap('racine');reel('racine',56)
 tap(64);tap(1);go(6)
 assert word(0x4482)==793
 snap('viser');reel('viser',70);tap(16);go(15)
 assert meta(162)==793 and ram()[159]==3
 tap(1);assert ram()[272]>0 and meta(274)==793
 save('racine');op(2,27);verify('racine')
 t=state()[14];old=ram()
 go(24,32);go(6);tap(128);tap(64);tap(16);tap(16);go(6)
 assert 180<=state()[58]<188
 snap('herbier');reel('herbier',72)
 for _ in range(6):tap(32)
 assert state()[14]==t and state()[7]==0 and old==ram()
 print('RACINE',state()[1],ram()[272],state()[3])
def extras(level):
 if detours and level==1:
  initial=ram()
  go(24,32);go(6);tap(64);tap(4);tap(4);tap(4);reel('aide',95)
  title=''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x),1)[0]) for x in range(16)).strip()
  assert state()[58]==77 and title=='RAPPEL',(state()[58],title)
  tap(32);tap(32);tap(32)
  assert initial==ram()
 if detours and level==3:
  walk(805);snap('jardin');reel('jardin',60)
  q=ram()[156];tap(16)
  assert ram()[50]==1 and ram()[156]==q+3
  walk(197);tap(16);reel('brassage',64);tap(16)
  assert ram()[164]==1
 if detours and level==4:
  walk(185);tap(16);assert state()[58]==34
  snap('livre');reel('livre',70);tap(16)
  assert ram()[51]==1 and terrain()[185]==1
 if detours and level==22:
  walk(824);snap('torche');reel('torche',68)
  tap(16);assert ram()[53]==61
  snap('allumee');reel('lumiere',60)
 if detours and level==7:
  walk(164);tap(16);reel('fabricant',66);walk(527);tap(16);walk(164);tap(16);reel('baguette',72);tap(16)
  assert ram()[186]==3
  print('FABRICANT',level,ram()[186])
 if detours and level==12:
  if meta(86)>=26 and ram()[85]:tap(32);tap(64);tap(16)
  walk(824);tap(16);reel('forgeron',80)
  for ore in (837,431,153):
   walk(ore);tap(16)
   if ore==153:reel('minerai',65)
  assert ram()[190]==15
  save('minerai');op(2,27);verify('minerai')
  walk(824);tap(16)
  if 'maille' in sys.argv:tap(8)
  reel('forge',78);tap(16)
  assert ram()[190]==(47 if 'maille' in sys.argv else 31)
  print('FORGE',level,ram()[190])
 if detours and level%5==4:
  region=level//5
  if meta(86)>=26 and ram()[85]:tap(32);tap(64);tap(16)
  walk(territory:=terrain().index(36));tap(16)
  walk(431);tap(16)
  assert state()[58]==24
  if region%2:tap(8)
  if level==4:reel('anneau',84)
  snap('anneau'+str(level));tap(16)
  mask=(1<<(region+1))-1
  assert ram()[187]==ram()[188]==mask and ram()[189]==1+region%2
  print('ANNEAU',level,territory,ram()[189],state()[4],state()[6])
  save('tresor'+str(level));op(2,27);verify('tresor'+str(level))
 if level==2:
  walk(824);tap(16);walk(528);tap(16);walk(824);tap(16);tap(16)
  assert ram()[127]==3
 if level==10:
  tap(32);tap(64);tap(2);tap(16)
  assert meta(128)==1
 if level in (2,7,12,17,22):
  walk(terrain().index(15));tap(16)
  assert ram()[126]==(1<<(level//5+1))-1
 if word(0x458) and not state()[18]&2:
  walk(state()[41]);tap(16)
  for _ in range(12):
   s=state()
   if not s[35]:break
   tap(paths(terrain(),s[1])[s[35]][0])
  assert state()[19]&8,state()
  walk(state()[41]);tap(16)
  assert state()[18]&2
  print('MIMIQUE',level,state()[4],state()[6])
 if level==22:
  save('infernal');op(2,27);verify('infernal')
  assert meta(102)==meta(104)==3
  tap(32);snap('equipement');tap(32)
reel('titre',45);tap(16);reel('depart',95);tap(16)
descend();ascend()
reel('victoire',96)
if film48:close48()
assert ram()[126]==ram()[132]==31 and meta(128)==1
if detours:
 assert ram()[191]==131
 assert ram()[50:53]==bytes([1,1,0]) and ram()[53]>0
 print('OK jardin, chaudron, bibliotheque et torche',ram()[53])
 assert list(ram()[186:190])==[3,31,31,1]
 assert ram()[190]==(47 if 'maille' in sys.argv else 31)
 print('OK fabricant, 5 cles de fer, 5 coffres et 4 remplacements')
print('OK cinq puits, cinq mimiques, fantome, tome, retour',frames,deltas,d.errors25())

