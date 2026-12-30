"""M146. La pureté efface le nuage sans annuler le choc."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-nuage'
monitor=True
def hud():
 go(10)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(line,meta(178),ram()[99],meta(100),state()[3])
 return line
tap(16)
assert d.geo_savedata_load(2,b'15-DM300.mcr')==1
op(2,27)
assert state()[2]==15 and state()[8]==1 and ram()[99]==2 and 'GAZ ACTIF' in hud()
h=state()[3]
tap(128)
assert ram()[99]==1 and state()[3]<=h-2 and 'GAZ ACTIF' in hud()
snap('gaz')
op(2,27)
tap(32);tap(64);tap(1);tap(8);tap(8);tap(16)
line=hud()
assert not ram()[99] and not meta(100) and meta(112)==5 and state()[3]>=h
assert 'CHOC' in line and 'GAZ' not in line and meta(178)==1
snap('purete')
save('pur')
for i in range(2):
 if i:op(2,27);verify('pur')
 before=state()[3]
 tap(128)
 assert not meta(178) and meta(112)==4 and state()[3]<before-5,state()
print('OK nuage dissipe choc maintenu',frames,d.errors25())
