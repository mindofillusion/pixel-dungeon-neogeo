"""M86. La cartographie du voleur est connue sans lecture, dans les deux ordres."""
exec(open("parchemins.py").read().split("for seed in")[0])
name+='-voleur'
for seed in (1,2):
 if seed==2:tap(1)
 for _ in range((2-state()[60])%4):tap(8)
 tap(16)
 assert state()[8]==seed and meta(36)==2
 old=ram()
 for which in (0,1):
  choose(which)
  expected='CARTOGRAPHIE' if (which^seed)&1 else 'INCONNU'
  print(seed,which,textline())
  assert expected in textline()
  snap(str(seed)+str(which))
  tap(32);tap(32);tap(32);tap(32)
  assert state()[14]==0 and state()[7]==0 and ram()==old
 save('voleur')
 op(2,27);verify('voleur')
 assert ram()[166:168]==bytes(2)
 tap(32);tap(128);tap(16)
assert d.errors25()==0
print('OK voleur',frames,deltas)

