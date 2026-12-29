"""M33. Lecture FIX, cibles vues, aucun tour ni munition."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-examen'
monitor=True
def line():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
def see(i,kind):
 assert state()[58]==11 and word(0x440)==i*2,(state(),line())
 p=state()[32+i]
 assert p and C.c_ubyte.from_address(w+0x3400+p).value
 print(i,p,line())
 assert line().strip().startswith(kind+' ') and int(line()[35:38])==state()[36+i]
 snap(kind.split()[0]+str(i))
tap(8);tap(16)
before=ram()
tap(32);tap(16);tap(64)
see(0,'RAT')
for k in (8,8,4,16):tap(k);see(0,'RAT')
tap(32);tap(32)
assert not state()[7] and ram()==before and state()[14]==0
tap(32);tap(16);tap(16)
assert not state()[32]
tap(32);tap(16);tap(64)
assert state()[58]==8 and state()[9]==115 and state()[14]==1
tap(32);tap(128);tap(16)
assert d.geo_savedata_load(2,b'Yog.mcr')==1
tap(32);go(22);tap(1)
s=state();before=ram()
tap(32);tap(16);tap(64)
see(0,'YOG')
tap(8);see(1,'POING PUTREFIE')
tap(8);see(2,'POING DE FEU')
tap(8);see(0,'YOG')
tap(4);see(2,'POING DE FEU')
tap(32);tap(32)
assert not state()[7] and state()[14]==s[14] and before==ram()
print('OK examen',frames,deltas,d.errors25())

