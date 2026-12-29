"""M62. Un jardin par region, recolte unique puis brassage."""
exec(open("checks.py").read().split("if __name__==")[0])
seed=int(sys.argv[2])
name+='-jardin'+str(seed)
monitor=True
for _ in range(seed-1):tap(1)
tap(16)
for floor in (1,2):
 walk(state()[23]);tap(16)
assert state()[2]==3
checkmap()
garden=805 if seed&1 else 185
assert terrain()[garden]==41 and terrain().count(41)==1
p=paths(terrain(),state()[1])[garden]
walk(garden)
assert ram()[156]<=6
before=ram()[156]
save('avant')
snap('soleil')
for trial in range(2):
 if trial:loadcard('avant');op(2,27);verify('avant')
 t=state()[14];tap(16)
 assert state()[14]==t+1 and ram()[156]==before+3 and ram()[50]==1 and terrain()[garden]==1
 assert terrain().count(41)==0
 tap(16)
 assert ram()[156]==before+3
snap('recolte')
op(4,28);op(8,29)
assert terrain()[garden]==1 and ram()[50]==1
walk(197)
q=ram()[156]
tap(16);tap(16)
assert ram()[156]==q-3 and ram()[164]==1
save('brasse');op(2,27);verify('brasse')
walk(state()[23]);tap(16);tap(16)
assert state()[2]==3 and terrain()[garden]==1 and ram()[50]==1
print('OK jardin',seed,garden,before,q,frames,deltas,d.errors25())
