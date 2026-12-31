"""M22. Guérison d'un empoisonnement et extinction dans un bassin."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-soins'
tap(1);tap(16);legacy_traps();tap(9);tap(9)
assert state()[8]==2
walk(199);tap(16)
tap(4);tap(1)
assert state()[1]==166 and meta(122)==4
tap(32);tap(64);tap(1);tap(16)
assert not meta(122) and state()[3]==word(0x448) and ram()[106]==1
snap('guerison')
tap(32);tap(128);tap(16)
for _ in range(7):tap(1)
tap(16);legacy_traps();tap(9);tap(9);tap(8)
assert state()[8]==9 and state()[1]==166 and meta(124)==3
hp=state()[3]
assert terrain()[198]==9
tap(2)
assert state()[1]==198 and not meta(124) and state()[3]==hp
snap('bassin')
print('OK deux dissipations',frames,d.errors25())

