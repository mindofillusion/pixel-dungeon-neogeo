"""M27. Plantation, reprise, activation par le héros et arrachage."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-plante'
monitor=True
def choose(which=0):
 tap(32);tap(64);tap(1);tap(128)
 if which:tap(8)
 assert state()[58]==24+which,state()
for _ in range(4):tap(1)
tap(16)
choose();tap(16);assert state()[9]==243
tap(9);tap(9)
walk(195)
choose(1);tap(16);assert state()[9]==242
choose();snap('menu');tap(32)
assert state()[58]==16
tap(128);tap(16)
assert meta(162)==195 and ram()[159]==1 and ram()[156]==0
tap(8);snap('champ')
save('active')
choose();tap(16);assert state()[9]==244
choose();tap(128)
assert not meta(162) and ram()[156]==0
op(2,27);verify('active')
assert meta(162)==195
tap(4)
assert state()[3]==word(0x448) and not meta(162) and not ram()[159]
snap('soin')
tap(32);tap(128);tap(16)
for _ in range(3):tap(2)
tap(16);tap(9);tap(9)
walk(132)
assert state()[8]==2 and ram()[157]==1
choose(1);tap(16)
assert meta(162)==132 and ram()[159]==2
tap(2);snap('feu');tap(1)
assert meta(124)==2 and not ram()[159] and not meta(162)
print('OK deux plantes, activation et annulation',frames,d.errors25())

