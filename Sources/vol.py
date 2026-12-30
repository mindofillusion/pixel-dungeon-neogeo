"""M121. Vol diagonal dans les cavernes après reprise Tengu."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-vol'
monitor=True
tap(16)
assert d.geo_savedata_load(2,b'10-Tengu.mcr')==1
op(2,27)
assert state()[2]==10
if state()[32]:fight()
walk(state()[23]);tap(16)
assert state()[2]==11 and state()[1]==165 and state()[32]==134,state()
tap(2)
print('obstacle',state())
assert state()[1]==197 and state()[32]==166
save('envol')
for i in range(2):
 if i:op(2,27);verify('envol')
 tap(6)
 print('vol',state())
 assert state()[1]==228 and state()[32]==197
 snap('diagonale')
 op(4,28);op(8,29)
 assert state()[32]==197
print('OK vol diagonal et escalier protege',frames,d.errors25())
