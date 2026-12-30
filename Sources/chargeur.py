"""M139. Campagne avec masse et cuir, puis plaque dans les profondeurs."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-chargeur'
monitor=True
def gear(level):
 if level in (1,2,21):
  before=state()[14]
  tap(32);tap(64);tap(4 if level==1 else 8);tap(64)
  tap(4 if level==1 else 8)
  tap(16)
  assert state()[14]==before+1 and state()[7]==0,state()
  save('palier');op(2,27);verify('palier')
 assert ram()[276]==2 and ram()[277]==(0 if level==1 else 1 if level<21 else 2)
 if level in (1,2,21,25):print('equipement',level,list(ram()[276:278]),meta(102),meta(104))
tap(16)
descend(gear=gear)
ascend()
assert state()[7]==3 and not d.errors25()
print('OK campagne equipee',frames,d.errors25())
