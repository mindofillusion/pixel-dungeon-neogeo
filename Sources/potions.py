"""M16. Identification, permutations, stocks déduits des coffres, reprise PD68."""
exec(open("checks.py").read().split("if __name__==")[0])
import itertools
name+='-fioles'
monitor=True
def line(i):
 # Le tampon CPU peut etre en pleine reconstruction a la fin d'une image.
 row=(1,2,27,28)[i]
 data=[C.string_at(d.vram()+2*(0x7000+row+32*j),2) for j in range(40)]
 return ''.join(chr(x[0]) for x in data).strip()
def select(col):
 tap(32);tap(64);tap(1)
 for _ in range(col):tap(8)
 assert state()[58]==16+col
 print('sélection',line(1),line(2))
 assert ['OR','RUBIS','JADE','AZUR'][col] in line(1) and 'STOCK' in line(1)
def cancel():
 tap(32);tap(32);tap(32)
 assert state()[7]==0
def drink(col):
 select(col);tap(16)
 assert state()[7]==0
def colours(seed):
 return list(itertools.permutations(range(4)))[(seed^(seed>>8))%24]
tap(16)
drink(0)
assert state()[9]==180 and state()[14]==0
tap(9);tap(9);walk(state()[40]);tap(16)
old=state()[14]
select(0);snap('inconnue')
assert 'INCONNU' in line(2) and '01' in line(1)
cancel()
assert state()[14]==old and not ram()[106]
drink(0)
assert state()[14]==old+1 and state()[3]==word(0x448) and ram()[106]==1
select(0);snap('connue')
assert 'GUERISON' in line(2) and '00' in line(1)
cancel();drink(0);assert state()[14]==old+1
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
assert state()[2]==20 and not any(ram()[106:116])
labels=['GUERISON','FORCE','VISION','PURETE']
for j,k in enumerate(colours(state()[8])):
 select(j)
 assert ('INCONNU' not in line(2))==(k==1)
 old=state()[14];tap(16)
 assert state()[9]==181+k and state()[14]==old+1 and ram()[106+j]==1
 select(j);assert labels[k] in line(2);cancel()
assert meta(114)==1 and meta(110)==20 and meta(112)==4
tap(32);tap(64);snap('effets');tap(32);tap(32)
save('fioles')
for i in range(20):tap(128)
assert meta(110)==meta(112)==0
op(2,27);verify('fioles')
assert meta(110)==20 and meta(112)==4 and meta(114)==1
tap(32);tap(128);tap(16)
for _ in range(5):tap(1)
tap(8);tap(16)
assert state()[8]==6 and meta(36)==1
tap(9);tap(9);walk(state()[40]);tap(16)
select(0);assert 'INCONNU' in line(2)
tap(16);assert colours(6)[0]==1 and meta(114)==1
print('OK deux graines, quatre effets, refus, carte et compteurs',frames,d.errors25())
