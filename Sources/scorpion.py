"""M51. Le tir des profondeurs et sa restauration."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-scorpion'
monitor=True
tap(16)
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
assert state()[2]==20
while state()[2]<23:
 logwhere('transit')
 walk(state()[23]);tap(16)
s=state()
logwhere('arrivee')
assert s[2]==23 and s[33]==495 and not s[17]&8192,s
# Eliminer la succube adjacente avant de mesurer les seuls degats du dard.
walk(134)
assert not state()[32]
walk(165)
for _ in range(6):
 if not meta(122) and not meta(124):break
 tap(128)
while state()[3]<word(0x448) and state()[6]:tap(64)
assert not meta(122) and not meta(124)
for _ in range(120):
 s=state()
 if meta(46):break
 assert s[3]>0 and not s[7]
 assert s[33]==495
 key=paths(terrain(),s[1])[495][0]
 tap(key)
print('visee',state(),meta(46))
assert meta(46)==state()[1]
go(12)
def message():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
assert 'EN JOUE' in message(),message()
snap('alerte')
save('alerte')
for i in range(2):
 if i:op(2,27);verify('alerte')
 assert 'EN JOUE' in message()
 h=state()[3]
 tap(128)
 print('tir',h,state()[3],state()[9],meta(104))
 assert h-state()[3]==max(1,5-meta(104)) and not meta(46) and state()[9]==346
 snap('tir')
op(2,27);verify('alerte')
s=state()
tap(paths(terrain(),s[1])[495][0])
assert state()[1]!=s[1] and state()[3]==s[3] and not meta(46),state()
snap('pas')
# Approche par le nord-ouest, sans declencher le piege incendiaire 494.
assert state()[1]==491
walk(493);walk(461);walk(462)
assert state()[33]==495 and state()[1]==462
assert not meta(46)
h=state()[3]
tap(128)
assert h==state()[3] and not meta(46)
print('OK scorpion',frames,deltas,d.errors25())

