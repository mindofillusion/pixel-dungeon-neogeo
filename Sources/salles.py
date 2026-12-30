"""M34. Sols compares sur SER5, reprise carte et RAM, retour aux plans historiques."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-salles'
monitor=True
for seed in range(1,5):
 if seed>1:tap(1)
 tap(16)
 assert state()[8]==seed and ram()[169]==10
 checkmap()
 old=make(seed,1,False,bends=True,shapes=True)[0]
 now=terrain()
 dif=[i for i in range(1024) if old[i]!=now[i]]
 print(seed,len(dif),dif)
 assert len(dif)>0 and all(old[i]==1 and now[i] in (2,4,9) for i in dif)
 if seed==1:
  tap(9);tap(9)
  walk(175);go(12);snap('pilier')
  now=terrain()
  save('salle');op(4,28);op(8,29)
  assert terrain()==now
  op(2,27);verify('salle');assert terrain()==now
 tap(32);tap(128);tap(16)
assert d.geo_savedata_load(2,b'M19.mcr')==1
tap(32);go(22)
assert ram()[169]==0 and ram()==Path('M19.ref').read_bytes()
s=state()
old=make(s[8],s[2],False)[0]
new=make(s[8],s[2],5)[0]
changed=[i for i in range(1024) if old[i]!=new[i]]
assert changed and all(terrain()[i]==old[i] for i in changed)
print('OK ancienne geometrie',s[2],len(changed),frames,deltas,d.errors25())

