"""M161. Contrôle du sol éclairé et des attributs SCB1 après reprise."""
from pathlib import Path
if Path('aescite.mcr').exists():
 exec(open("checks.py").read().split("if __name__==")[0])
 monitor=True
 tap(16)
 assert d.geo_savedata_load(2,b'aescite.mcr')==1
 op(2,27)
 while state()[2]<22:
  walk(state()[23]);tap(16)
else:
 exec(open("torche.py").read().split("assert terrain()[824]")[0])
name+='-halo161'
assert terrain()[824]==43
walk(794);walk(824)
def check(label,on):
 go(18)
 p=state()[1];tiles=[]
 for x in range(21):
  for y in range(13):
   tile,a=struct.unpack('<HH',C.string_at(d.vram()+2*(64*(x+1)+2*y),4))
   if tile!=102:
    assert a>>8!=103
    continue
   gx=x+word(0x2b2);gy=y+word(0x2b4)
   lit=on and abs(gx-p%32)+abs(gy-p//32)<=2
   assert a>>8==(103 if lit else 205),(gx,gy,tile,a>>8,p)
   if lit:tiles.append((gx,gy))
 print(label,p,tiles)
 assert bool(tiles)==on
 snap(label)
check('ombre',False)
tap(16)
assert ram()[53]==61
check('halo',True)
save('clair')
walk(823)
check('pas',True)
op(2,27);verify('clair')
check('reprise',True)
print('OK rayon et reprise',frames,d.errors25())
