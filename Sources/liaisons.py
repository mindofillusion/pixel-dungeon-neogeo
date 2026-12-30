"""M109. Les douze liaisons, par le port 1 du SER5, sans modification RAM."""
exec(open("checks.py").read().split("if __name__==")[0])
from passages import passage
name+='-liaisons'
monitor=True
taken=set();visited=set();zones=set()
for seed in (4,7,9,10,12,13,14,17,34,38,45,53):
 assert state()[7]==4
 for _ in range(seed-state()[8]):tap(1)
 tap(16);checkmap()
 assert state()[8]==seed
 edge,q,k=passage(seed,1,state()[44:56])
 step=(32 if q//32<15 else -32) if k==1 else (1 if q%32<15 else -1)
 center=q+5*step
 tap(9);tap(9)
 p=paths(terrain(),state()[1])
 walk(min((q-3*k,q+3*k),key=lambda x:len(p[x])))
 assert terrain()[center]==4
 tap(128)
 assert state()[17]&(1<<edge) and word(0x4e2)==q
 walk(center);go(12)
 assert terrain()[center]==10
 gold=state()[4]
 tap(16)
 assert state()[4]==gold+4 and terrain()[center]==11
 op(4,28);walk(q);op(8,29)
 assert state()[1]==center and terrain()[center]==11 and word(0x4e2)==q
 print('liaison',edge,'graine',seed,'centre',center,'etat',state()[18],flush=True)
 taken.add(edge);visited.add(center);zones.add((seed+1)&3)
 tap(32);tap(128);tap(16)
assert len(taken)==12 and len(visited)==4 and len(zones)==4,(taken,visited,zones)
print('OK douze passages, quatre centres, quatre tirages',frames,d.errors25())
