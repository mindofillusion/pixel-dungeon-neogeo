"""Après balance aes 36402 0 1. Contrôle du deuxième champ et des poursuivants."""
exec(open("checks.py").read().split("if __name__==")[0])
from reference import moves
name+='-s36402-j0-h1'
english='en' in sys.argv
if english:go(42,128);go(12)
def line():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
loadcard('retour')
tap(32);go(30);verify('retour')
assert meta(38)==meta(40)==1 and ram()[169]==10
name+='-appel'+('en' if english else 'fr')
monitor=True
walked=0
seen=set()
def field():
 return C.string_at(w+0x6c00,1024)
for level in range(26,0,-1):
 s=state()
 assert s[2]==level
 if any(s[32:36]) and level%5:
  m=terrain()
  steps=field()
  reach=paths(m,s[23])
  assert not steps[s[23]]
  for x in reach:
   if x!=s[23]:
    y=x+moves[steps[x]]
    assert len(reach[y])+1==len(reach[x])
  go(20)
  count=sum(bool(x) for x in s[32:36])
  print(level,line())
  assert str(count)+(' FOE' if english else ' ENNEMI') in line()
  if not seen:snap('pursuit')
  seen.add(level)
  op(4,28);old=ram()
  op(8,29)
  assert field()==steps and old==ram()
 for i in range(180):
  t=state()
  if t[1]==t[22]:break
  assert t[7]==0
  if t[3]<14 and t[6]:tap(64);continue
  vision=C.string_at(w+0x3400,1024)
  tap(128)
  for a,b in zip(t[32:36],state()[32:36]):
   if a and b and a!=b and not vision[a] and not C.string_at(w+0x3400+a,1)[0]:
    walked+=1
 assert state()[1]==s[22]
 tap(16)
print('poursuites',walked,sorted(seen))
assert state()[7]==3 and walked>0 and seen
print('OK appel',frames,d.errors25())
