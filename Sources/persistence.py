"""M6 : personnes et cartes du banc isolées. Les fautes ne modifient que le support simulé."""
exec(open('checks.py').read().split("if __name__==")[0])
def mount(f):
 assert d.geo_savedata_load(2,(f+'.mcr').encode())==1
def inject(b):
 assert len(b)==2048
 C.memmove(ptr,bytes(b),2048)
def core():
 return ram()[:56]+ram()[60:]
def check(f):
 assert core()==f and d.errors25()==0 and state()[7]==0,state()
def menu():
 tap(32);tap(128);tap(16);assert state()[7]==4
def resume():
 tap(64);go(12);assert state()[9]==92 and state()[7]==0,state()
def fail(k,m):
 old=core();before=card()
 op(k,m);check(old);assert before==card()
 print('refus',k,m,'carte et partie intactes')
blank=card()
pins=63
tap(64);assert state()[7]==4 and state()[9]==30
tap(16)
first=core()
tap(9);tap(9);op(4,28);manual=core()
menu();resume();check(first)
op(8,29);check(manual)
walk(state()[23]);tap(16);go(10)
assert state()[2]==2
floor=core()
tap(9);menu();resume();check(floor)
snap('automatique')
op(8,29);check(manual)
print('OK deux points RAM autonomes, traversée sans carte')
pins=15
fail(2,33)
for f,level in [('Cite',20),('Yog',25),('Amulette',26),('Surface',1)]:
 mount(f);original=card();op(2,27);assert state()[2]==level and card()==original
 print('M5 relue',f,level)
mount('Yog');op(2,27);base=core()
for _ in range(5):tap(1)
for _ in range(80):
 if state()[7]==2:break
 tap(16)
assert state()[7]==2,state()
snap('mort');resume();check(base)
print('OK mort et retour automatique au 25')
original=card()
pins=79
fail(1,36)
snap('protection')
pins=15
tap(32);tap(1);before=card()
pins=63;tap(16);go(24)
assert state()[9]==31 and card()==before
check(base);snap('retrait')
tap(1);op(8,29);check(base)
pins=15
for mutation in ['crc','cles','etage','fragment','profondeur']:
 x=bytearray(original)
 i=64*x[67]
 assert x[i:i+4]==b'PIXE'
 x[i+dict(crc=65,cles=181,etage=284,fragment=45,profondeur=61)[mutation]]^=128
 if mutation!='crc':
  x[i+56:i+60]=struct.pack('>I',zlib.crc32(x[i:i+56]+x[i+60:i+832]))
 inject(x);fail(2,37)
snap('invalide')
inject(bytes(2048));fail(2,32);fail(1,32)
for corruption in ('copie','cycle','hors_limite','tronque'):
 x=bytearray(original);j=x[67]
 x[192+j]={'copie':99,'cycle':j,'hors_limite':32,'tronque':1}[corruption]
 if corruption!='copie':x[256+j]=x[192+j]
 inject(x);fail(1,34);fail(2,34)
snap('fat')
foreign=bytearray(original);foreign[65:67]=b'XY'
inject(foreign);op(1,26)
occupied=card()
assert occupied[65:67]==b'XY'
i=64*occupied[67]
assert occupied[i:i+832]==foreign[i:i+832]
fail(1,35);snap('pleine');op(2,27);check(base)
mount('Amulette');op(2,27)
inject(blank)
for j in range(8):
 tap(4 if j%2 else 8)
 op(1,26);expected=core();tap(2);op(2,27);check(expected)
assert d.geo_savedata_save(2,(name+'-M6.mcr').encode())==1
Path(name+'-M6.ref').write_bytes(ram())
print('OK saturation, 8 écritures avec relecture, CRC, retraits, FAT',frames)
