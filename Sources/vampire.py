"""M126. La chauve-souris ne laisse qu'une seule potion."""
exec(open("vol.py").read().split("tap(2)")[0])
name+='-vampire'
s=state()
assert s[8]==1
save('avant')
for i in range(2):
 if i:op(2,27);verify('avant')
 for k in range(4):
  if not state()[32]:break
  tap(9)
 print('gain',state())
 assert not state()[32] and state()[19]&1 and state()[6]==s[6]+1 and state()[9]==489
 assert meta(68)==meta(202)==state()[6]
 snap('soin')
 op(4,28);op(8,29)
 tap(128)
 assert not state()[32] and state()[6]==s[6]+1
save('apres');op(2,27);verify('apres')
assert state()[6]==s[6]+1
print('OK potion unique sur reprise RAM et carte',frames,d.errors25())
