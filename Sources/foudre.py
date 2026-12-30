"""M142. Foudre, avec et sans eau et sans changement de parité."""
exec(open("gravure.py").read().split("tap(16)\nrune(0,'MANQUANTE')")[0])
name+='-foudre'
for seed in (1,11):
 if seed==11:
  tap(32);tap(128);tap(16)
  for _ in range(10):tap(1)
 tap(16)
 assert state()[8]==seed
 for level in (1,2):
  walk(state()[41]);tap(16)
  walk(state()[23])
  if level==1:tap(16)
 save('palier')
 damage=[]
 for active in (False,True):
  if active:
   op(2,27);verify('palier')
   rune(1,'DEFINITIF');tap(16)
   assert ram()[278]==2
  else:tap(128)
  tap(16)
  s=state()
  assert s[2]==3 and s[32]==134 and (terrain()[134]==9)==(seed==11)
  tap(9)
  damage.append(s[36]-state()[36])
  print(seed,active,s[14],damage[-1])
  snap(str(seed)+'-'+str(int(active)))
 assert damage[1]-damage[0]==(2 if seed==11 else 0),damage
print('OK deux terrains',frames,d.errors25())
