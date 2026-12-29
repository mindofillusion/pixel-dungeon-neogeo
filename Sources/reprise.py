"""M54. Relire les sauvegardes rejetees autrefois en conservant les originaux."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-restaure'
monitor=True
tap(16)
for n in range(49,54):
 file=Path('M%d.mcr'%n)
 ref=file.with_suffix('.ref').read_bytes()
 raw=file.read_bytes()
 assert len(raw)==2048 and len(ref)==832
 assert d.geo_savedata_load(2,str(file).encode())==1
 op(2,27)
 assert card()==raw
 assert ram()==ref,(n,[(i,x,y) for i,(x,y) in enumerate(zip(ram(),ref)) if x!=y][:8])
 assert state()[17]&0x6000
 assert bool(meta(46))==(n in (51,52))
 snap('M'+str(n))
 op(4,28);tap(128);op(8,29)
 assert ram()==ref and card()==raw and file.read_bytes()==raw
 print('OK',n,len(ref),hashlib.sha256(ref).hexdigest())
print('OK 5 anciennes cartes relues et 5 reprises RAM',frames,d.errors25())
