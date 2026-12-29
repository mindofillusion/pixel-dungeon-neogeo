"""M18. Cellules réellement publiées dans le plan FIX Geolith."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-sac'
monitor=True
def rows():
 return [''.join(chr(C.string_at(d.vram()+2*(0x72a7+y*2+32*x),1)[0]) for x in range(16)) for y in range(7)]
def inspect18(tag):
 t=state()[14];tap(32)
 a=rows()
 print(tag,a)
 snap(tag)
 assert a[0]==f'ARME +{meta(102)} ARMURE+{meta(104)}'
 assert a[4]==f'VISION {meta(110):02} GAZ {meta(112):02}'
 assert a[5].endswith(f'+{meta(114):02}')
 tap(32)
 assert rows()==['\0'*16]*7,rows()
 assert state()[14]==t
 return a
tap(16)
assert inspect18('depart')[1].endswith('00')
tap(9);tap(9);walk(state()[40]);tap(16)
a=inspect18('coffre')
assert a[1].endswith('01') and '1 0 0 0' in a[3]
tap(32);tap(64);tap(4);tap(16)
assert inspect18('arme')[1].endswith('00') and meta(102)==1
snap('ferme')
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
a=inspect18('cite')
assert a[1].endswith('04') and '4 4 4 4' in a[3]
for k in (1,2,3):
 tap(32);tap(64);tap(1)
 for _ in range(k):tap(8)
 tap(16)
a=inspect18('effets')
assert '4 3 3 3' in a[3] and meta(114)==1
assert all(v[0]==1 for v in deltas),deltas
print('OK sac ouverture fermeture progression fioles',frames,deltas,d.errors25())

