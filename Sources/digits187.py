"""M187. Saisie des cinq chiffres au stick, sans débit avant départ."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-digits187'
def edit():
 go(7,129);go(7)
 assert word(0x4ec)==1 and state()[7]==4
if 'ram' in sys.argv:change(1)
edit()
tap(2);tap(2)
assert state()[8]==65535
tap(32)
assert state()[8]==1 and not word(0x4ec)
edit()
tap(1)
assert state()[8]==2
go(735)
assert not word(0x4ec) and word(0x40c)
tap(128);go(12)
assert not word(0x40c) and state()[7]==4 and state()[8]==1
if 'arcade' in sys.argv:assert word(0x404)==1
edit()
for j in range(5):tap(4)
assert word(0x4ec)==5
for digit in (5,4,3,2,0):
 for _ in range(digit):tap(1)
 tap(8)
assert state()[8]==54321
print(line(27),line())
assert ('CONFIRM' if 'ram' in sys.argv else 'VALIDER') in line()
snap('edit')
go(25,16);go(9)
assert not word(0x4ec) and state()[7]==4 and state()[8]==54321
assert state()[60:62]==(0,0)
if 'arcade' in sys.argv:assert word(0x404)==1
tap(16);checkmap()
assert state()[8]==54321
if 'arcade' in sys.argv:assert not word(0x404)
else:
 op(4,28);op(8,29)
 assert state()[8]==54321
print('OK 54321',frames,d.errors25())
