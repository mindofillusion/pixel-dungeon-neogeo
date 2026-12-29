"""M63. Les deux runes depuis la meme bibliotheque."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-livres'
monitor=True
tap(16)
for floor in (1,2,3):
 walk(state()[23]);tap(16)
assert state()[2]==4
checkmap()
assert terrain()[185]==42 and not any(ram()[51:53])
walk(185);save('avant')
for kind in (0,1):
 if kind:loadcard('avant');op(2,27);verify('avant')
 t=state()[14];old=ram()
 tap(16);tap(8);tap(32)
 assert ram()==old and state()[14]==t and terrain()[185]==42
 tap(16)
 if kind:tap(8)
 assert state()[58]==34+kind
 snap('choix'+str(kind))
 tap(16)
 assert state()[14]==t+1 and ram()[51+kind]==1 and ram()[52-kind]==0
 assert terrain()[185]==1
 save('pris'+str(kind));op(2,27);verify('pris'+str(kind))
 assert terrain()[185]==1
 tap(32);tap(64);tap(4);tap(128)
 if kind:tap(8)
 assert state()[58]==28+kind
 snap('sac'+str(kind));tap(16)
 assert ram()[166+kind]==1
 if kind:assert state()[1]!=185
 else:assert ram()[800:]==bytes([255])*32
 save('lu'+str(kind));op(2,27);verify('lu'+str(kind))
 assert terrain()[185]==1
print('OK deux livres',frames,deltas,d.errors25())
