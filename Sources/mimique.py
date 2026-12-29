"""M23. Combat du coffre vivant, reprise et versement unique."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-mimique'
monitor=True
tap(16);tap(16)
for i in range(1,4):
 checkmap()
 assert not word(0x458)
 walk(state()[40]);tap(16)
 walk(state()[23]);tap(16)
assert state()[2]==4 and word(0x458) and not state()[35] and ram()[132]==1
checkmap()
walk(state()[41]);save('dort')
assert not state()[19]&8
tap(16);assert state()[35] and not state()[18]&2 and state()[9]==223
snap('reveil')
save('vivant')
pos=state()[35]
tap(16);assert state()[9]==224 and state()[35]==pos
op(2,27);verify('vivant')
assert state()[35]==pos and state()[39]==12
for _ in range(8):
 if not state()[35]:break
 tap(paths(terrain(),state()[1])[state()[35]][0])
assert state()[19]&8 and not state()[35]
save('vaincu')
op(2,27);verify('vaincu')
walk(state()[41]);gold=state()[4]
tap(16);assert state()[18]&2 and state()[4]==gold+16
snap('butin')
tap(16);assert state()[4]==gold+16
save('vide');op(2,27);verify('vide')
assert state()[18]&2 and not state()[35]
loadcard('dort');op(2,27);verify('dort')
assert not state()[35] and not state()[18]&2
tap(16);assert state()[35]==pos
print('OK mimique, quatre reprises et or unique',frames,d.errors25())

