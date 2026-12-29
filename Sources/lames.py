"""M71. Lames spectrales contre une cible visible, avec temoins hors champ."""
exec(open("armure.py").read().split("def royal(")[0])
name+='-lames'
j=3
def power():
 go(24,32);go(6);tap(128);tap(8);tap(16);go(6)
 assert state()[58]>=80
 snap('menu')
 tap(16);go(5)
assert d.geo_savedata_load(2,('Roi%d.mcr'%j).encode())==1
op(2,27)
t=state()[14];h=state()[3]
power()
assert state()[9]==402 and state()[14]==t and state()[3]==h,state()
while state()[2]<22:
 walk(state()[23]);tap(16)
for i in range(120):
 s=state()
 v=C.string_at(w+0x3400,1024)
 if any(p and v[p] for p in s[32:36]):break
 tap(paths(terrain(),s[1])[s[32]][0])
else:raise AssertionError('sans cible')
print('avant',s)
snap('avant')
damage=4+(s[14]&1)+meta(114)
if not meta(116):damage+=meta(102)+3*bool(meta(174))+2*(ram()[190]==31)
power();a=state();print('apres',a)
assert a[14]==s[14]+1 and a[7]==0
# Le premier ennemi survit et riposte au contact. La carte porte armure +3.
assert s[32] and s[32]-s[1]==-31 and meta(104)==3 and a[36]>0
regen=int(a[14]%10==0 and meta(86)<36)
assert a[3]==s[3]-s[3]//3+regen-1,(a[3],s[3])
hits=hidden=kills=0
for k,p in enumerate(s[32:36]):
 if not p:continue
 if v[p]:
  hits+=1
  life=max(0,s[36+k]-damage-2*bool(s[17]&(4096<<k)))
  assert a[36+k]==life and bool(a[32+k])==bool(life)
  if not life:kills+=1
 else:
  hidden+=1
  assert s[36+k]==a[36+k] and a[32+k]==p
assert hits and hidden and a[4]-s[4]==2*kills
snap('apres')
save('salve');tap(128);op(2,27);verify('salve')
print('OK salve',hits,hidden,kills,frames,deltas,d.errors25())


