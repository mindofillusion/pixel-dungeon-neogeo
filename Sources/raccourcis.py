"""M30. Maintien, rebouclage, relâchement, annulation et mémorisation."""
exec(open("checks.py").read().split("if __name__==")[0])
hero=int(sys.argv[2]) if len(sys.argv)>2 else 0
name+='-rapide'+(str(hero) if hero else '')
for _ in range(hero):tap(8)
monitor=True
def hold():
 go(24,32);go(6)
 assert state()[7]==1 and state()[58]==30+ram()[168],state()
tap(16)
assert meta(36)==hero
go(10,32);go(5)
assert state()[58]==0 and state()[7]==1
tap(32)
hold();snap('debut')
tap(4);assert state()[58]==37
tap(8);assert state()[58]==30
for _ in range(3):tap(2)
go(25,32);go(4)
assert state()[58]==0 and state()[7]==1 and not ram()[168]
tap(32)
hold()
for i in range(3):tap(8)
snap('choix');tap(16)
assert state()[58]==14 and ram()[168]==3
tap(32);tap(32);tap(32)
assert state()[14]==0
save('favori')
hold();tap(8);tap(16)
assert state()[58]==22 and ram()[168]==4
tap(32);tap(32);tap(32)
op(2,27);verify('favori')
hold();snap('reprise')
assert state()[58]==33
tap(8);tap(8);tap(16)
assert state()[58]==7 and ram()[168]==5
tap(32);tap(32)
assert state()[14]==0 and state()[7]==0
print('OK choix rapide et reprise',frames,deltas,d.errors25())

