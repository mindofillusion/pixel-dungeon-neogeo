"""M28. Deux recettes alternatives avec le même chaudron et les mêmes graines."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-chaudron'
monitor=True
tap(16);tap(16)
for floor in (1,2):
 while 2 in terrain():
  trail=paths(terrain(),state()[1])
  goal=min((i for i,t in enumerate(terrain()) if t==2),key=lambda p:len(trail[p]))
  walk(goal)
  assert terrain()[goal]!=2
 walk(state()[23]);tap(16)
assert state()[2]==3 and ram()[156:158]==bytes([3,5]),list(ram()[156:159])
checkmap();snap('entree')
walk(197)
save('pret')
for kind,color in ((0,0),(1,2)):
 if kind:
  loadcard('pret');op(2,27);verify('pret')
 t=state()[14];tap(16)
 assert state()[58]==26
 tap(8);tap(32);assert state()[58]==0 and state()[14]==t
 tap(16)
 if kind:tap(8)
 snap('recette'+str(kind))
 tap(16)
 assert state()[14]==t+1 and ram()[164+kind]==1 and ram()[156+kind]==(0,2)[kind]
 assert state()[9]==258+color,state()
 snap('produit'+str(kind))
 tap(16);tap(16)
 assert state()[9]==256 and state()[14]==t+1
 save('sec');op(2,27);verify('sec')
 tap(32);tap(64);tap(1)
 for _ in range(color):tap(8)
 snap('fiole'+str(kind));tap(16)
 assert ram()[106+color]==1
 if kind:assert meta(112)==5
 save('bu');op(2,27);verify('bu')
 print('OK recette',kind,color,list(ram()[156:166]))
print('OK deux recettes',frames,d.errors25())

