"""M65. Deux nouveaux symboles visibles apres decouverte et avant collecte."""
exec(open("plan.py").read().split("tap(16);walk(state()[40])")[0])
name+='-lieux'
tap(16)
for floor in (1,2):
 walk(state()[23]);tap(16)
for floor,p,color in ((3,805,0x204a),(4,185,0x504c)):
 assert state()[2]==floor
 tap(32);assert mark(p)!=color;tap(32)
 walk(p);walk(p+1)
 check(p,color,'vu'+str(floor))
 walk(p);tap(16)
 if floor==4:tap(16)
 walk(p+1)
 tap(32);assert mark(p)!=color;tap(32)
 if floor==3:walk(state()[23]);tap(16)
print('OK deux lieux',frames,deltas,d.errors25())
