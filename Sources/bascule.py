"""M138. C passe d’une catégorie à l’autre sans équiper la proposition."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-bascule'
for available in (False,True):
 if available:
  walk(state()[40]);tap(16)
  enter();tap(8);equip(1)
 before=ram();old=card()
 enter()
 assert 'C ARMURES' in line()
 tap(4)
 tap(64)
 assert state()[58]==204 and 'C ARMES' in line()
 tap(8);tap(64)
 assert state()[58]==200+int(available) and 'EN MAIN' in line()
 tap(64);tap(32)
 assert state()[58]==15
 tap(32);tap(32);tap(32)
 assert state()[7]==0 and ram()==before and card()==old
print('OK bascule sans effet',frames,d.errors25())
