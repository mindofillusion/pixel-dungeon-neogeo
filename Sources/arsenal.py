"""M130. Trois armes, deux coffres et annulation."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-arsenal'
monitor=True
def line(row=0x701c):
 return ''.join(chr(C.string_at(d.vram()+2*(row+32*x),1)[0]) for x in range(40))
def enter():
 tap(32);tap(64);tap(4);tap(64)
 print('choix',state()[58],line(0x701b),line())
 assert state()[58]==200+ram()[276] and 'EN MAIN' in line()
def cancel():
 tap(32);tap(32);tap(32);tap(32)
 assert state()[7]==0
def equip(idx):
 t=state()[14]
 assert 'EQUIPER' in line(),line()
 tap(16)
 assert ram()[276]==idx and state()[14]==t+1 and not state()[7],state()
tap(16)
before=ram()
enter()
for i in (1,2):
 tap(8);tap(16)
 assert 'FERME' in line() and state()[58]==200+i
tap(8);tap(4);cancel()
assert before==ram()
walk(state()[40]);tap(16)
enter();tap(8);snap('dague');equip(1)
if 'ram' in sys.argv:op(4,28);op(8,29)
else:save('dague');op(2,27);verify('dague')
assert ram()[276]==1
enter();tap(8);assert 'FERME' in line()
cancel()
walk(state()[41]);tap(16)
enter();tap(8);snap('masse');equip(2)
op(4,28);op(8,29)
assert ram()[276]==2
enter();tap(8);equip(0)
assert ram()[276]==0
print('OK armes',frames,d.errors25())
