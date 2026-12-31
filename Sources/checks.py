"""M5. Pilotage du port 1, lecture RAM et comparaison de la campagne."""
exec(open("session.py").read())
read='read' in sys.argv
duel='duel' in sys.argv
def loadcard(f):
 assert d.geo_savedata_load(2,(name+f+'.mcr').encode())==1
if read:loadcard('avant')
exec('for f in range(800):'+b)
def ram():return C.string_at(w+0x2000,832)
def meta(i):return word(0x2000+i)
def op(key,msg):
 tap(32);tap(key);tap(16);go(12)
 assert state()[9]==msg and state()[7]==0 and d.errors25()==0,(msg,state())
def legacy_traps():
 # Import a genuine M200 turn-zero save, then restore the requested card pins.
 # The legacy trap tests still exercise the retail ROM.
 global pins
 seed=state()[8]
 assert state()[2]==1 and state()[14]==0 and meta(36)==0
 old=pins
 pins=15
 try:
  assert d.geo_savedata_load(2,f'aeslegacy{seed}.mcr'.encode())==1
  op(2,27)
  assert state()[8]==seed and terrain()[166]==24 and state()[14]==0
 finally:
  pins=old
def save(f):
 op(1,26)
 assert d.geo_savedata_save(2,(name+f+'.mcr').encode())==1
 Path(name+f+'.ref').write_bytes(ram())
 assert zlib.crc32(ram()[:56]+ram()[60:])==int.from_bytes(ram()[56:60],'big')
def verify(f):
 assert ram()==Path(name+f+'.ref').read_bytes(),(f,state())
def logwhere(t):
 s=state();print(t,s[2],'pos',s[1],'hp',s[3],'or',s[4],'potions',s[6],'cles',meta(180),'amulette',meta(40),'frames',frames,flush=True)
 assert not d.errors25() and s[7]==0,s
def fight():
 d0=state()[2]
 if d0==25 and state()[1]==655:
  # Le pas depuis l'escalier rend les deux poings visibles à distance 5.
  tap(1)
  for _ in range(8):
   if not any(state()[33:35]):break
   if meta(36)!=3 and meta(80)>=(3 if meta(36)==1 else 8):break
   tap(32);tap(16);tap(8)
   assert state()[58]==7 and word(0x440) in (2,4),state()
   tap(16)
  while state()[3]<min(word(0x448)-11,52) and state()[6]:tap(64)
  print('approche Yog',state()[33:35],state()[3],state()[6],meta(80))
 for i in range(96):
  s=state()
  if not s[32]:break
  assert s[7]==0 and s[3]>0,s
  if meta(178)==2 and i<8:snap('charge'+str(d0))
  if s[3]<=16 and s[6] and s[36]>10:tap(64);continue
  if meta(178) and s[1]//32<=19 and s[36]>20 and d0!=10:tap(2);continue
  choices=paths(terrain(),s[1])
  target=min((x for x in s[33:35] if x),key=lambda p:len(choices[p]),default=s[32])
  dx=(target%32)-(s[1]%32);dy=target//32-s[1]//32
  if max(abs(dx),abs(dy))==1:
   tap((1 if dy<0 else 2 if dy else 0)|(4 if dx<0 else 8 if dx else 0))
  else:
   tap(choices[target][0])
 assert not state()[32] and meta(180)==d0//5,state()
 snap('cle'+str(d0))
def descend(skill=None,gear=None):
 for level in range(state()[2],26):
  s=state();logwhere('DESCENTE')
  assert s[2]==level
  if not (duel or read):checkmap()
  if skill and level==22:skill(level)
  if meta(86)>=26 and ram()[85] and not meta(40) and level%5!=0:
   tap(32);tap(64);tap(16)
   print('REPAS',level,state()[14],meta(86),ram()[85])
  if level%5==0:
   if not duel and level==25:save('avant')
   fight()
  else:
   if level in (6,11,16,21):
    old=state();tap(4);tap(16)
    assert state()[58]==10
    snap('marche'+str(level))
    tap(16)
    assert state()[4]==old[4]-(8 if ram()[189]==1 else 10) and state()[6]==old[6]+1,state()
    if state()[4]>=10:tap(16);tap(16)
   if 'careful' in sys.argv and level>1 and level!=21:
    # Search and disarm near the entrance. No access to hidden terrain.
    tap(128);tap(128)
   walk(state()[40]);tap(16)
   if level in (1,6,11,16,21) and 'sans' not in sys.argv:
    tap(32);tap(64);tap(4 if level in (1,21) else 8);tap(16)
    assert meta(102)+meta(104)==level//5+1,state()
   if level in (7,12,17) or level<=4:
    walk(state()[41]);tap(16)
    if word(0x458) and not state()[18]&2:
     for _ in range(12):
      s=state()
      if not s[35]:break
      tap(paths(terrain(),s[1])[s[35]][0])
     assert state()[19]&8,state()
     walk(state()[41]);tap(16);assert state()[18]&2
   if level in (1,3,4,7,12,17,21,24):snap('niveau'+str(level))
  walk(state()[23])
  if gear:gear(level)
  if level%5==4:
   while state()[3]<29 and state()[6]:tap(64)
  if level in (5,10,15,20):
   op(4,28);old=ram();tap(16);op(8,29);assert old==ram()
   if level==20:
    save('cite')
    if skill:skill(level)
  tap(16)
 logwhere('TEMPLE');assert state()[2]==26
 checkmap()
 snap('temple')
 walk(132);tap(16)
 assert meta(40)==1 and terrain()[132]==29
 snap('amulette')
 tap(16);assert meta(40)==1 and state()[9]==71
 if not duel:save('retour')
def ascend():
 for level in range(26,0,-1):
  logwhere('RETOUR')
  assert state()[2]==level and meta(40)==1 and meta(180)==5
  if meta(86)>=26 and ram()[85] and not meta(40) and level%5!=0:
   tap(32);tap(64);tap(16)
   print('REPAS',level,state()[14],meta(86),ram()[85])
  if level%5==0:assert state()[32]==0
  for i in range(180):
   s=state()
   if s[1]==s[22]:break
   assert s[7]==0,s
   if s[3]<14 and s[6]:tap(64);continue
   tap(128)
  assert state()[1]==state()[22],state()
  if level in (26,25,21,15,10,5,1):snap('retour'+str(level))
  if level==1 and not duel:save('surface')
  tap(16)
 assert state()[7]==3,state()
 snap('victoire')
 print('OK 26 profondeurs, 5 cles, amulette, surface',frames)
if __name__=='__main__':
 if duel:assert state()[2]==25 and state()[7]==0
 elif read:
  tap(32);go(30);verify('avant')
 else:
  assert state()[7]==4,state()
  tap(16);checkmap()
  tap(16);assert state()[7]==0
 descend()
 ascend()
