"""M100. Vérification des portes décalées et d'une carte à plan droit."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-coudes'
monitor=True
tap(16);checkmap()
assert state()[8]==1 and ram()[169]==10
g=state()[44]
assert g==138 and terrain()[g]==5 and terrain()[170]==4
walk(g);go(12)
assert terrain()[g]==6 and state()[17]&1
snap('porte')
old=terrain()
op(4,28);tap(128);op(8,29)
assert terrain()==old and state()[1]==g and state()[44]==g
if 'ram' not in sys.argv:
 save('porte');tap(128);op(2,27);verify('porte')
 assert terrain()==old and state()[44]==g
 for seed in range(1,6):
  base='M96-'+str(seed)
  assert d.geo_savedata_load(2,(base+'.mcr').encode())==1
  op(2,27)
  assert ram()==Path(base+'.ref').read_bytes() and ram()[169]==5 and state()[8]==seed
  checkmap()
  assert terrain()!=make(seed,1,6,first_traps=True)[0]
  if seed==1:assert state()[44]==170 and terrain()[170]==5
  print('ancien plan',seed,state()[44:56])
print('OK coudes',frames,deltas,d.errors25())
