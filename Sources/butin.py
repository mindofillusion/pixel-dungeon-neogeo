"""M106. Visibilité des coffres, priorité au joueur et disparition du repère."""
exec(open("plan.py").read().split("tap(16);walk(state()[40])")[0])
from passages import passage
name+='-butin'
def hidden(p):
 old=ram();tap(32)
 assert mark(p)!=0x0043,(p,mark(p))
 tap(32);assert old==ram()
tap(16)
first,second=state()[40:42]
hidden(second)
tap(9);tap(9)
walk(first);check(first,0x308f,'heros')
walk(165);check(first,0x0043,'ordinaire')
walk(first);tap(16);walk(165);hidden(first)
walk(second);walk(495);check(second,0x0043,'milieu')
walk(second);tap(16);walk(495);hidden(second)
tap(32);tap(128);tap(16)
for _ in range(3):tap(1)
tap(16)
assert state()[8]==4
edge,q,k=passage(4,1,state()[44:56])
tap(9);tap(9);walk(q-3*k)
hidden(330);tap(128);hidden(330)
walk(330);check(330,0x308f,'reserve')
walk(q);check(330,0x0043,'secret')
walk(330);tap(16);walk(q);hidden(330)
print('OK trois coffres',frames,deltas,d.errors25())
