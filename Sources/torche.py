"""M64. Vue, duree, reprises et extinction d'une torche."""
exec(open("checks.py").read().split("if __name__==")[0].replace('range(state()[2],26)','range(state()[2],22)').split(" logwhere('TEMPLE')")[0])
name+='-torche'
monitor=True
tap(16);descend()
assert state()[2]==22
checkmap()
assert terrain()[824]==43 and not ram()[53]
def visible():
 return {i for i,v in enumerate(C.string_at(w+0x3400,1024)) if v}
walk(794);walk(824)
while state()[3]<word(0x448) and state()[6]:tap(64)
assert not state()[32]
walk(823)
tap(32)
addr=0x7047+32*12+12
assert struct.unpack('<H',C.string_at(d.vram()+2*addr,2))[0]==0x0054
snap('plan');tap(32);walk(824)
go(65)
dark=visible()
assert max(max(abs(i%32-24),abs(i//32-25)) for i in dark)<=3
snap('ombre')
t=state()[14];tap(16)
lit=visible()
print('vue',len(dark),len(lit),sorted(lit-dark))
assert state()[14]==t+1 and ram()[53]==61 and terrain()[824]==1
assert dark<lit
snap('flamme')
save('allumee');op(2,27);verify('allumee')
assert visible()==lit and ram()[53]==61
for left in range(60,0,-1):
 tap(128)
 assert ram()[53]==left and state()[7]==0
 if left==2:
  op(4,28);op(8,29)
  assert visible()==lit and ram()[53]==2
assert visible()==dark and terrain()[824]==1
go(65);snap('eteinte')
save('eteinte');op(2,27);verify('eteinte')
assert ram()[53]==1 and visible()==dark
walk(825);tap(16);assert state()[2]==21
tap(16);assert state()[2]==22 and terrain()[824]==1
print('OK 60 tours, carte et RAM',frames,deltas,d.errors25())
