"""M112. Lancer sur un piège visible, annulation et reprise."""
exec(open("plantes.py").read().split("for _ in range(4):")[0])
for _ in range(4):tap(1)
tap(16);legacy_traps()
choose();tap(64)
assert state()[7]==0 and state()[9]==242 and not state()[14]
tap(9);tap(9);walk(195)
assert ram()[156]==1
name+='-neutraliser'
walk(165)
assert terrain()[166]==24 and state()[8]==5 and ram()[156]==1
choose();tap(64);tap(8)
assert not word(0x4482)
for _ in range(5):tap(32)
assert not state()[7]
tap(128)
assert terrain()[166]==25 and ram()[285]==1
def aim():
 choose();tap(64);tap(8);go(6)
 assert word(0x4482)==166
 snap('viser')
aim()
t=state()[14];old=ram()
tap(32)
assert ram()==old and state()[14]==t and terrain()[166]==25
tap(64);tap(8);tap(16);go(25)
assert ram()[285]==2 and ram()[156]==0 and terrain()[166]==1
assert state()[14]==t+1 and meta(162)==166 and ram()[159]==1
snap('plante')
if 'ram' in sys.argv:op(4,28);tap(8);op(8,29)
else:save('germe');tap(8);op(2,27);verify('germe')
assert terrain()[166]==1 and ram()[285]==2 and meta(162)==166
tap(8)
assert not meta(162) and not meta(122) and not meta(124) and state()[1]==166
print('OK piege remplace et plante activee',frames,d.errors25())
