"""M24. Import de six cartes produites par les ROM historiques sur le SER5."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-import'
monitor=True
tap(16)
for marker in ('M18','M19','M20','M21','M22','M23'):
 src=Path(marker+'.mcr')
 raw=src.read_bytes()
 assert len(raw)==2048
 ref=Path(marker+'.ref').read_bytes()
 assert len(ref)==832
 assert d.geo_savedata_load(2,str(src).encode())==1
 op(2,27)
 assert ram()==ref,(marker,[(k,a,b) for k,(a,b) in enumerate(zip(ram(),ref)) if a!=b][:12])
 assert card()==raw
 print(marker,state()[2],state()[3],list(ram()[122:133]),hashlib.sha256(raw).hexdigest())
 tap(32);snap(marker);tap(32)
 save(marker)
 op(2,27);verify(marker)
 assert raw==src.read_bytes()
print('OK 6 cartes de 2048 octets, 6 images PD68 exactes',frames,d.errors25())

