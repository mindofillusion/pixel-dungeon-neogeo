"""M137. Le grade vaut pour toutes les pièces du même type."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-grades'
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
for side in (4,8,8):
 tap(32);tap(64);tap(side);tap(16)
assert meta(102)==1 and meta(104)==2
save('grades');op(2,27);verify('grades')
for side,grade in ((4,1),(8,2)):
 before=ram()
 tap(32);tap(64);tap(side);tap(64)
 for idx in range(3):
  print(line(0x701b))
  assert line(0x701b).endswith('GRADE +'+str(grade))
  snap(str(side)+'-'+str(idx))
  tap(8)
 cancel()
 assert before==ram()
print('OK six grades et retour gratuit',frames,d.errors25())
