"""Comparaison MVS dans un cœur jetable. Ne pas lancer sur une borne."""
from pathlib import Path
import sys
assert sys.argv[1]=='mvs'
lab='shadow' in sys.argv
s=Path('probe.py').read_text()
a,b=s.split('for f in range(800):',1)
if lab:
 # Déclarer 2 octets de DIP + la copie auto, sur la ROM en mémoire du banc.
 a=a.replace('sha=hashlib',"""raw=bytearray(cart[4096:4096+512])
def header(offset,seq):
 for i,x in enumerate(seq):cart[4096+((offset+i)^1)]=x
assert bytes(raw[i^1] for i in range(270,276))==bytes.fromhex('001001000002')
header(270,bytes.fromhex('00105afe0342'))
sha=hashlib""")
exec(a)
d.geo_mem_ptr.restype=C.c_void_p
sz=C.c_size_t()
p=d.geo_mem_ptr(4,C.byref(sz))
assert sz.value==65536
def nv():return C.string_at(p,sz.value)
image='isolated-'+str(lab)+'.nv'
if 'reload' in sys.argv:
 assert d.geo_savedata_load(0,image.encode())==1
exec('for f in range(800):'+b.replace("snap('depart')","pass"))
print('déclaration longue',lab,'second processus','reload' in sys.argv)
print('données PD68 en NVRAM au menu',nv().count(b'PD68'),'point auto mémoire',C.string_at(w+0x5b00,4))
tap(16)
assert state()[7]==0
before=nv()
walk(state()[23]);tap(16);go(120)
checkpoint=C.string_at(w+0x5b00,832)
assert checkpoint[20:24]==b'PD68' and state()[2]==2
n=nv()
print('octets NVRAM modifiés pendant le trajet',sum(x!=y for x,y in zip(n,before)))
print('copie entière retrouvée',checkpoint in n,'signature PD68 retrouvée',b'PD68' in n)
if 'reload' not in sys.argv:
 assert d.geo_savedata_save(0,image.encode())==1
print('OK observation',frames,d.errors25())
