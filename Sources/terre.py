"""M82. Planter devant le crabe, encaisser, reprendre et briser l'armure."""
exec(open("jardin.py").read().split("for trial in range(2):")[0])
name+='-terre'
tap(16)
assert ram()[63]==1
walk(state()[23]);tap(16)
s=state();print('arrivee',s)
assert s[2]==4 and s[1]==825 and s[32]==794 and terrain()[793]==1
if s[3]<15:tap(64)
tap(32);tap(64);tap(1);tap(128);tap(4)
assert state()[58]==26
snap('selection')
tap(64);tap(1);go(6)
assert word(0x4482)==793
snap('cible');tap(16)
assert ram()[159]==3 and ram()[63]==0 and meta(162)==793
go(16);snap('germe')
save('germe');op(2,27);verify('germe')
tap(1)
print('ancrage',state()[:18],ram()[272:276])
assert state()[1]==793 and not ram()[159] and 0<ram()[272]<=word(0x448)
assert ram()[273]==4 and meta(274)==793
save('ancre')
x=ram()[272];life=state()[3]
def wait_crab():
 prior=ram()[272]
 draw=word(0x2a6)
 tap(128)
 # Rebuild every damage and DR pair, including complete absorption.
 loss=0
 for _ in range(5):
  if draw==word(0x2a6):break
  draw=(draw*25173+13849)&65535
  raw=2+((draw>>8)&1)
  draw=(draw*25173+13849)&65535
  dr=(3 if meta(176) else 1)*(2+meta(104))
  loss+=max(0,raw-((draw*(1+dr))>>16))
 assert draw==word(0x2a6)
 assert ram()[272]==max(0,prior-loss),(prior,loss,ram()[272],meta(176),meta(104))
for _ in range(16):
 wait_crab()
 if ram()[272]<x:break
assert 0<ram()[272]<x and state()[3]>=life
snap('absorption')
tap(2);assert state()[1]==825 and meta(272)==meta(274)==0
op(2,27);verify('ancre')
assert ram()[272]==x and state()[1]==793
for i in range(96):
 if not ram()[272]:break
 wait_crab()
assert meta(272)==meta(274)==0 and state()[3]>0
print('OK protection',seed,x,i,frames,deltas,d.errors25())
