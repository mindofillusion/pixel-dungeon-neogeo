"""M107. Quatre directions du passage et indication au croisement."""
exec(open("checks.py").read().split("if __name__==")[0])
from passages import passage
name+='-bifurcation'
monitor=True
def line():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40)).strip()
previous=1
for seed,heading,step in ((4,'DROITE',1),(6,'GAUCHE',-1),(9,'BAS',32),(13,'HAUT',-32)):
 for _ in range(seed-previous):tap(1)
 previous=seed;tap(16);checkmap()
 assert state()[8]==seed
 edge,q,k=passage(seed,1,state()[44:56])
 tap(9);tap(9)
 walk(q-3*k);tap(128)
 assert word(0x4e2)==q
 walk(q);go(68)
 print(seed,q,heading,line())
 assert 'COFFRE '+heading in line()
 snap(heading)
 if 'ram' in sys.argv:op(4,28);op(8,29)
 else:save(heading);op(2,27);verify(heading)
 go(90)
 assert 'COFFRE '+heading in line()
 center=q+5*step
 style=(seed+1)&3
 assert all(terrain()[center+j]==(1,1,4,9)[style] for j in (-33,-31,31,33))
 walk(center);go(10)
 snap('depot'+str(seed))
 gold,flasks,meals=state()[4],state()[6],ram()[85]
 tap(16)
 print('butin',style,state()[9],state()[4]-gold,state()[6]-flasks,ram()[85]-meals)
 assert state()[4]==gold+4 and state()[6]==flasks+(style==3) and ram()[85]==meals+(style==2)
 if 'ram' in sys.argv:op(4,28);op(8,29)
 else:save('coffre');op(2,27);verify('coffre')
 tap(16)
 assert state()[4]==gold+4 and state()[6]==flasks+(style==3) and ram()[85]==meals+(style==2)
 walk(q);go(75)
 assert terrain()[q+5*step]==11 and 'PASSAGE SECRET' not in line()
 tap(32);tap(128);tap(16)
print('OK quatre bifurcations',frames,d.errors25())
