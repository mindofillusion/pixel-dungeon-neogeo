"""M154. Se retirer devant les deux gardes, vérifier parité et reprise."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-garde154'
monitor=True
tap(16)
assert d.geo_savedata_load(2,b'20-Roi.mcr')==1
op(2,27)
assert state()[33:35]==(558,560) and state()[1]==591
h=state()[3]
tap(2)
print('avance',state())
assert state()[33:35]==(590,592) and state()[1]==623 and state()[3]==h
save('gardes')
for i in range(2):
 if i:op(2,27);verify('gardes')
 tap(2)
 print('pause',state())
 assert state()[33:35]==(590,592) and state()[1]==655
 tap(128)
 print('retour',state())
 assert state()[33:35]==(622,624) and state()[1]==655
 snap('poursuite')
 op(4,28);op(8,29)
 assert state()[33:35]==(622,624)
print('OK deux gardes et parite',frames,d.errors25())
