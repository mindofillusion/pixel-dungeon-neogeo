"""M149. Une seule recette disponible et choix manuel toujours possible."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
name+='-recette'
tap(16)
for floor,spots in ((1,(442,749)),(2,(528,195))):
 for pos in spots:
  if terrain()[pos]==2:walk(pos)
 walk(state()[23]);tap(16)
walk(197)
print('stock',list(ram()[156:158]))
assert ram()[156]<3 and ram()[157]>=3
old=ram()
tap(16);assert state()[58]==27
snap('feu')
tap(4);assert state()[58]==26
tap(16);assert state()[9]==257 and old==ram()
tap(16);assert state()[58]==27
tap(16)
assert ram()[165]==1 and ram()[157]==old[157]-3 and state()[9]==260
op(4,28);op(8,29)
assert ram()[165]==1
print('OK selection feu seule et refus gratuit',frames,d.errors25())
