"""Plans 7. Contrôle du plan neuf et reprise d'une partie version 6."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
name+='-contours'
tap(16);checkmap()
assert ram()[169]==10
changed=0
for seed in range(1,6):
 if seed>1:
  tap(32);tap(128);tap(16);tap(1);tap(16)
 assert state()[8]==seed and ram()[169]==10
 checkmap()
 new=terrain()
 old,c,r,g=make(seed,1,6)
 assert tuple(g)==state()[44:56]
 diff=[i for i in range(1024) if old[i]!=new[i]]
 assert all({old[i],new[i]}=={1,4} for i in diff)
 changed+=len(diff)
 print('graine',seed,'cases différentes',len(diff))
 if 'ram' in sys.argv:
  op(4,28);tap(128);op(8,29)
 else:
  save(str(seed));tap(128);op(2,27);verify(str(seed))
 assert terrain()==new
assert changed>0
if 'ram' not in sys.argv:
 for seed in range(1,6):
  base='M100-'+str(seed)
  assert d.geo_savedata_load(2,(base+'.mcr').encode())==1
  op(2,27)
  assert ram()==Path(base+'.ref').read_bytes() and ram()[169]==6 and state()[8]==seed
  checkmap()
print('OK contours',changed,frames,deltas,d.errors25())
