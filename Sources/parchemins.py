"""M29. Identification, refus et persistance des deux parchemins."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-runes'
monitor=True
def choose(which=0):
 tap(32);tap(64);tap(4);tap(128)
 if which:tap(8)
 assert state()[58]==28+which
def textline():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
for seed in (1,2):
 if seed==2:tap(1)
 tap(16)
 assert state()[8]==seed
 choose();tap(16)
 assert state()[9]==268 and state()[14]==0
 walk(state()[41]);tap(16)
 save('avant')
 old=state()
 choose();snap('inconnu'+str(seed))
 assert 'INCONNU' in textline()
 tap(32);tap(32);tap(32);tap(32)
 assert state()[14]==old[14] and state()[7]==0
 choose();tap(16)
 after=state()
 assert after[14]==old[14]+1 and ram()[166:168]==bytes([1,0])
 if seed==1:
  assert ram()[800:]==bytes([255])*32
 else:
  assert old[1]!=after[1] and terrain()[after[1]]==1 and after[1] not in after[32:36]
 snap('lecture'+str(seed))
 save('lu');op(2,27);verify('lu')
 choose();snap('identifie'+str(seed))
 assert ('CARTOGRAPHIE' if seed==1 else 'TELEPORTATION') in textline()
 tap(16);assert state()[14]==after[14] and state()[9]==268
 loadcard('avant');op(2,27);verify('avant')
 choose();tap(16)
 assert state()[1]==after[1]
 print('OK graine',seed,old[1],after[1])
 tap(32);tap(128);tap(16)
assert d.geo_savedata_load(2,b'Yog.mcr')==1
tap(32);go(15)
assert state()[2]==25
old=state()[14];used=ram()[166:168]
choose(state()[8]&1);tap(16)
assert state()[9]==271 and state()[14]==old and ram()[166:168]==used,state()
print('OK deux effets, reprise, refus devant Yog',frames,d.errors25())

