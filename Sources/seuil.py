"""M135. Examiner et franchir le seuil des six PV par un boomerang."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-seuil'
tap(32);tap(128);tap(16)
tap(4);tap(16)
assert meta(36)==3
for i in (40,41):
 walk(state()[i]);tap(16)
walk(state()[23])
save('palier')
def assess(expected):
 before=ram()
 tap(32);tap(16);tap(64)
 print(state()[36],line())
 assert expected in line() and word(0x440)==0
 snap(str(index)+'-'+str(state()[36]))
 tap(32);tap(32)
 assert ram()==before
for index,title in ((1,'DAGUE'),(2,'MASSE')):
 if index==2:op(2,27);verify('palier')
 enter();tap(8 if index==1 else 4);equip(index)
 tap(16)
 assert state()[2]==2 and state()[36]==8
 assess(title+(' -1' if index==1 else ' +2'))
 tap(32);tap(16);tap(16);go(22)
 assert state()[36]==6,state()
 assess(title+(' +2' if index==1 else ' -1'))
 power=4+(state()[14]&1)+(2 if index==1 else -1)
 tap(9)
 assert state()[36]==max(0,6-power),state()
print('OK deux armes seuil 6 PV',frames,d.errors25())
