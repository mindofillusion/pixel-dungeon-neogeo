"""M67. Deblocage et classe du kit royal dans les quatre reprises M54."""
exec(open("journal.py").read().split("def journal(")[0])
name+='-royale'
tap(16)
def royal(job):
 t=state()[14];old=ram();c=card()
 go(24,32);go(6);tap(8);tap(8)
 q=state()[58];tap(128);tap(8);go(6)
 assert q==32 and state()[58]==62
 print(job,rows(),meta(180))
 if job<0:
  tap(16);assert state()[58]==62
 else:
  assert rows()[6]=='A ARMURE ROYALE'
  tap(16);go(6)
  print(rows())
  assert state()[58]==82 and rows()[1]==['GUERRIER','MAGE','VOLEUR','CHASSEUSE'][job] and 'GARDE +1' in rows()
  h=state()[3]
  assert rows()[2]==f'COUT    {h//3:02d} PV' and rows()[5]==f'APRES   {h-h//3:02d} PV',rows()
  snap('fiche'+str(job))
  tap(32);assert state()[58]==62
 tap(32);assert state()[58]==q
 tap(32);tap(32)
 assert state()[14]==t and state()[7]==0 and ram()==old and card()==c
royal(-1)
for j in range(4):
 assert d.geo_savedata_load(2,('Roi%d.mcr'%j).encode())==1
 op(2,27)
 assert meta(36)==j and meta(180)==4
 royal(j)
print('OK quatre armures',frames,deltas,d.errors25())

