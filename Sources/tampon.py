"""M96. Une impulsion de B pendant le déplacement, sans tour supplémentaire."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
name+='-tampon'
tap(16);go(25)
go(1,8)
assert state()[24] and state()[14]==1,state()
go(2);go(1,32);go(12)
print('apres impulsion',state()[7],state()[14],state()[24])
assert state()[7]==1 and state()[14]==1
snap('sac')
tap(32);go(12)
assert not state()[7] and state()[14]==1
go(1,8);go(1);go(11,32)
assert state()[7]==1 and state()[14]==2 and state()[58]==0
go(24,32)
print('maintien',state()[7],state()[58],state()[63],state()[14])
assert state()[58]>=30 and state()[14]==2
print('OK sac et raccourci',state()[58],frames,deltas)
