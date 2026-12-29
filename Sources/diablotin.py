"""M55. Contrat et jetons, y compris apres une reprise a la manette."""
exec(open("checks.py").read().split("if __name__==")[0].replace('range(state()[2],26)','range(state()[2],17)').split(" logwhere('TEMPLE')")[0])
name+='-diable'
monitor=True
tap(16);descend()
assert state()[2]==17
checkmap()
assert terrain()[164]==40 and not ram()[191]
tap(4);go(10);snap('rencontre')
assert state()[1]==164
def count():
 return sum((ram()[284+20*(level-1)]&(7 if level==18 else 15)).bit_count() for level in range(17,20))
def hunt(goal):
 for _ in range(250):
  s=state()
  n=count()
  if n>=goal:return
  assert s[2]==17 and not s[7] and s[3]>0,s
  if s[3]<24 and s[6]:tap(64);continue
  paths17=paths(terrain(),s[1])
  key=min((paths17[e] for e in s[32:36] if e),key=len)[0]
  tap(key)
  if count()!=n:
   print('moine',count(),'seuil',ram()[191],state()[9])
   if ram()[191]:assert state()[9]==351+goal-count(),state()
 raise AssertionError(state())
save('avant')
for late in (0,1):
 if late:
  loadcard('avant');op(2,27);verify('avant')
  hunt(1);walk(164)
  assert not ram()[191] and count()==1
 tap(16)
 goal=3+late
 assert ram()[191]==goal and state()[9]==354,state()
 snap('contrat'+str(late))
 hunt(goal)
 snap('jetons'+str(late))
 save('fin'+str(late))
 op(2,27);verify('fin'+str(late))
 walk(164)
 assert count()>=goal
 tap(16)
 assert ram()[191]==goal and state()[58]==30
 tap(32);assert state()[58]==0 and terrain()[164]==40
 snap('retour'+str(late))
print('OK deux contrats',frames,deltas,d.errors25())
