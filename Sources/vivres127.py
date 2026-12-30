"""M127. Butin du premier crabe et du premier moine."""
exec(open("flanc.py").read().split("assert state()[2]==3")[0].replace('range(state()[2],3)','range(state()[2],4)'))
name+='-provisions'
for depth in (4,16):
 if depth==16:
  assert d.geo_savedata_load(2,b'15-DM300.mcr')==1
  op(2,27);fight();walk(state()[23]);tap(16)
 assert state()[2]==depth
 if ram()[85]==5:tap(32);tap(64);tap(16)
 n=ram()[85]
 print('avant',depth,n,state())
 assert n<5
 save('avant')
 for k in range(2):
  if k:op(2,27);verify('avant')
  for i in range(8):
   if not state()[32]:break
   tap(9)
  print('apres',depth,ram()[85],state())
  assert not state()[32] and ram()[85]==n+1 and state()[9]==490
  snap('repas'+str(depth))
  op(4,28);op(8,29)
  tap(128)
  assert ram()[85]==n+1
print('OK deux rations',frames,d.errors25())
