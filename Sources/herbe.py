"""M26. Parcelles uniques, reprise et secours par dix gouttes."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-rosees'
monitor=True
for i in range(4):tap(1)
tap(16);tap(9);tap(9)
assert terrain()[195]==2
walk(195)
assert terrain()[195]==terrain()[196]==1
assert ram()[133]&1 and ram()[156:159]==bytes([1,0,1])
snap('recolte')
tap(32);snap('reserve');tap(32)
save('herbe')
walk(196);walk(195)
assert ram()[156:159]==bytes([1,0,1])
op(2,27);verify('herbe')
assert terrain()[195]==terrain()[196]==1
for floor in range(1,5):
 if floor>1:checkmap()
 walk(state()[40]);tap(16)
 while 2 in terrain() and ram()[158]<10:
  a=ram()[158]
  trail=paths(terrain(),state()[1])
  goal=min((i for i,t in enumerate(terrain()) if t==2),key=lambda p:len(trail[p]))
  walk(goal)
  assert ram()[158]>a
 print('parcelles',floor,list(ram()[133:138]),list(ram()[156:159]),state()[3])
 if ram()[158]==10:break
 walk(state()[23]);tap(16)
assert ram()[158]==10
save('plein');op(2,27);verify('plein')
tap(32);snap('plein');tap(32)
old=meta(172)
for k in range(1800):
 if not ram()[158]:break
 tap(128)
assert state()[7]==0 and not ram()[158] and state()[3]==word(0x448) and old==meta(172),state()
snap('secours')
op(2,27);verify('plein')
assert ram()[158]==10
print('OK 10 gouttes, ankh conservee, reprise',frames,d.errors25())

