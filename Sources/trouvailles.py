"""M133. Les deux premières paires de coffres et leurs commandes."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-trouvailles'
for depth,pair,stick in ((1,('DAGUE','MASSE'),'GAUCHE'),(2,('CUIR','PLAQUE'),'DROITE')):
 assert state()[2]==depth
 for i in range(2):
  walk(state()[40+i]);tap(16);go(12)
  hint=line()
  print(depth,state()[1],state()[9],hint)
  assert pair[i] in hint and stick in hint,hint
  snap(pair[i])
  assert not ram()[276] and not ram()[277]
 if depth==1:walk(state()[23]);tap(16)
print('OK quatre trouvailles',frames,d.errors25())
