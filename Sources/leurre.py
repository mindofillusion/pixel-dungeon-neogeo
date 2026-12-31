"""M113. Attirer le rat sur les dalles, puis vérifier le coup fatal."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-leurre'
monitor=True
for seed in range(1,5):
 if seed>1:tap(1)
 tap(16);legacy_traps()
 if seed==4:tap(9)
 life=state()[36];gold=state()[4]
 tap(128)
 assert ram()[285]==1 and terrain()[166]==25
 if 'ram' in sys.argv:op(4,28)
 else:save('avant')
 for trial in range(2):
  if trial:
   if 'ram' in sys.argv:op(8,29)
   else:op(2,27);verify('avant')
  tap(10);go(12)
  s=state()
  print(seed,trial,s[1],s[32],life,s[36],s[9],s[19],s[4],ram()[285])
  assert s[1]==198 and terrain()[166]==1 and ram()[285]==2
  if seed<4:
   assert s[32]==166 and s[36]==life-(4,3,5)[seed-1] and s[9]==465+seed
  else:
   assert not s[32] and not s[36] and s[19]&1 and s[4]==gold+2 and s[9]==469
  snap(str(seed))
 if 'ram' in sys.argv:op(4,28);op(8,29)
 else:save('apres');op(2,27);verify('apres')
 assert state()[36]==s[36] and terrain()[166]==1
 tap(32);tap(128);tap(16)
print('OK dalles, degats, or et reprise',frames,d.errors25())
