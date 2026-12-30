"""M46. Quinze minerais, reprise en cours et choix de forge."""
exec(open("checks.py").read().split("if __name__==")[0].replace('range(state()[2],26)','range(state()[2],12)').split(" logwhere('TEMPLE')")[0])
name+='-forge'
monitor=True
tap(16);descend()
assert state()[2]==12
checkmap()
walk(824);tap(16)
assert ram()[190]==1
snap('mission')
for i,pos in enumerate((837,431,153)):
 if state()[3]<20 and state()[6]:tap(64)
 walk(pos)
 assert terrain()[pos]==39
 sounds=[]
 for frame in range(14):
  go(1,16 if frame<3 else 0)
  if word(0x422):sounds.append(word(0x422))
 print('mine',pos,sounds)
 assert 59 in sounds
 assert ram()[190]==(9,13,15)[i]
 save('filon'+str(i));op(2,27);verify('filon'+str(i))
 assert terrain()[pos]==1
walk(824);save('choix')
for k in range(2):
 if k:loadcard('choix');op(2,27);verify('choix')
 tap(16);tap(32);assert ram()[190]==15 and state()[58]==0
 tap(16)
 if k:tap(8)
 snap('choix'+str(k))
 tap(16);assert ram()[190]==31+k*16 and terrain()[824]==1
 op(4,28);op(8,29)
 assert ram()[190]==31+k*16 and terrain()[824]==1
go(24)
tile,attrs=struct.unpack('<HH',C.string_at(d.vram()+2*1408,4))
assert meta(36)==0 and tile in (3261,3262) and attrs>>8==20,(tile,attrs)
snap('metal')
print('OK forge',frames,deltas,d.errors25())

