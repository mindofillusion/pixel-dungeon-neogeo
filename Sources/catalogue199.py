"""M199. Les 34 cartes fournies, retrait du lecteur puis reprise RAM."""
exec(open("checks.py").read().split("if __name__==")[0])
from lire_carte import extraire,lecture
name+='-catalogue'
monitor=True
if not aes:go(42,128);go(12)
tap(16)
entries={}
for line in Path('CARDS-SHA256.txt').read_text().splitlines():
 digest,label=line.split('  ')
 p=Path(label)
 assert p.name==label and p not in entries
 assert digest==hashlib.sha256(p.read_bytes()).hexdigest(),p
 entries[p]=digest
assert len(entries)==55
counts={}
for p in entries:
 if p.suffix!='.mcr':continue
 data=p.read_bytes()
 payload=extraire(data)
 old=p.with_suffix('.ref')
 if old in entries:assert old.read_bytes()==payload
 assert lecture(data)==lecture(payload)
 pins=15
 assert d.geo_savedata_load(2,str(p).encode())==1
 op(2,27)
 assert card()==data
 active=ram()
 assert state()[8]==int.from_bytes(payload[34:36],'big') and state()[2]==payload[60]
 assert state()[1]==int.from_bytes(payload[70:72],'big')
 assert word(0x4e6)==int(not aes)
 diffs=[n for n in range(832) if active[n]!=payload[n]]
 assert not diffs,(p,diffs)
 print(p.name,'layout',payload[169],'updated',diffs,'depth',state()[2])
 pins=63
 op(4,28)
 saved=ram()
 view=terrain()
 op(8,29)
 assert ram()==saved and terrain()==view and card()==data,p
 assert p.read_bytes()==data
 counts[payload[169]]=counts.get(payload[169],0)+1
assert sum(counts.values())==34
print('OK 34 cartes et 34 reprises RAM',counts,frames,d.errors25())
