"""M61. Modeles historiques et deux ambiances a la manette."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-ambiance'
monitor=True
for seed in range(1,6):
 if seed>1:tap(1)
 tap(16);checkmap()
 assert state()[8]==seed and ram()[169]==10
 old=make(seed,1,1,bends=True,shapes=True)[0]
 now=terrain()
 dif=[i for i in range(1024) if old[i]!=now[i]]
 style=(seed^1)&3
 print(seed,style,len(dif))
 if style in (1,2):
  assert len(dif)>0 and all(old[i]==1 and now[i]==(9 if style==1 else 2) for i in dif)
 else:assert not dif
 save(str(seed));op(2,27);verify(str(seed));assert terrain()==now
 tap(9);tap(9)
 walk(175);go(12);snap('salle'+str(seed))
 tap(32);tap(128);tap(16)
assert d.geo_savedata_load(2,b'M49.mcr')==1
tap(32);go(22)
assert ram()==Path('M49.ref').read_bytes() and ram()[169]==1
assert all(terrain()[i]==v for i,v in enumerate(make(1,1,1,first_traps=True)[0]) if v==1 and i!=170)
print('OK deux ambiances',frames,deltas,d.errors25())
