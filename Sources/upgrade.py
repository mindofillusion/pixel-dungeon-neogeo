"""M15. Dépense des parchemins depuis la manette et relecture carte."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-forge'
monitor=True
def select(item):
 tap(32);tap(64);tap(4 if item==0 else 8)
 assert state()[58]==14+item,state()
def apply(item,msg):
 before=state()[14]
 select(item);tap(16)
 assert state()[7]==0 and state()[9]==msg,state()
 assert state()[14]==before+int(msg in [168,169])
tap(16)
apply(0,166)
tap(9);tap(9)
walk(state()[40]);tap(16)
select(0);snap('arme')
tap(8);assert state()[58]==15
tap(32);assert state()[58]==9
tap(32);tap(32)
assert meta(102)==meta(104)==0
apply(0,168);assert meta(102)==1
apply(1,166);assert meta(104)==0
save('forge')
tap(16);apply(0,166)
op(2,27);verify('forge')
assert meta(102)==1
print('OK parchemin unique, annulation et carte')
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
assert meta(102)==meta(104)==0
for i in range(3):apply(1,169)
select(1);snap('armure');tap(16)
assert state()[9]==167 and meta(104)==3
apply(0,168)
apply(0,166)
save('forge2')
op(2,27);verify('forge2')
assert meta(102)==1 and meta(104)==3
print('OK import, limites et relecture',frames,d.errors25())
