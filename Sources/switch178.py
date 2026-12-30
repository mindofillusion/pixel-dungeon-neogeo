"""M178. Aucun défi transitoire et aller-retour FR/EN sur la même partie."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-switch178'
initial=state()[61]
for length in (4,26):
 go(length,128)
 assert state()[61]==initial and word(0x4e6)==0
 go(8)
 initial^=1
 assert state()[61]==initial and word(0x4e6)==0
go(36,136);go(8)
assert state()[61]==initial and word(0x4e6)==0 and state()[60]==1
tap(4)
tap(16);tap(9);tap(9)
assert not state()[32]
if 'ram' in sys.argv:op(4,28)
else:save('fr')
original=ram()
tap(32);tap(128);tap(16)
assert state()[7]==4
for i in range(50):
 go(1,128)
 assert state()[61]==initial
go(12)
assert word(0x4e6)==1
if 'ram' in sys.argv:
 tap(64);go(15);op(8,29)
else:tap(32);go(22)
assert ram()==original and state()[7]==0
snap('resume')
tap(128)
if 'ram' in sys.argv:op(4,28)
else:save('en')
again=ram()
tap(32);tap(128);tap(16);change(0)
if 'ram' in sys.argv:
 tap(64);go(15);op(8,29)
else:tap(32);go(22)
assert again==ram() and not word(0x4e6)
print('OK FR EN FR 832 octets',frames,d.errors25())
