"""M10. Partie neuve du mage, faim et achats, aucune carte."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-provisions'
pins=63
tap(8);tap(16)
tap(32);tap(16);tap(16)
assert state()[32]==0
while state()[14]<260:go(3,128);go(3)
assert meta(86)==26 and not meta(80)
for step in range(90):
 s=state()
 if any(p and C.c_ubyte.from_address(w+0x3400+p).value for p in s[32:36]):break
 candidates=paths(terrain(),s[1]);tap(min((candidates[p] for p in s[32:36] if p),key=len)[0])
tap(32);tap(16);assert state()[58]==7
tap(16);assert meta(80)==1
t=state()[14];tap(32);tap(64);tap(16)
assert meta(80)==meta(82)==0 and state()[14]==t+3 and meta(84)==0x900
print('OK repas du mage',state()[14])
for level in range(1,6):
 logwhere('route')
 if level==5:
  fight()
  # M127. Le premier crabe de cette graine donne une cinquième ration.
  assert ram()[85]==5
  for _ in range(260):
   if meta(86)>=26:break
   tap(128)
  tap(32);tap(64);tap(16)
  assert ram()[85]==4 and state()[9]==126,state()
 elif level!=2:
  walk(state()[40]);tap(16)
 walk(state()[23])
 if level==4:
  while state()[3]<29 and state()[6]:tap(64)
 tap(16)
assert state()[2]==6 and not meta(172)
tap(4)
print('boutique',state()[4],meta(84),ram()[92])
def buy(k):
 t=state()[14];gold=state()[4];stock=ram()[92]
 tap(16)
 for i in range(k):tap(8)
 tap(16)
 print('achat',k,state()[9],state()[4],ram()[92])
 if state()[9]<140:
  assert (t,gold,stock)==(state()[14],state()[4],ram()[92])
 return state()[9]
assert buy(1)==141
assert meta(84)==0x905
assert buy(1)==139
snap('plein')
assert buy(2)==142 and meta(172)==1
assert buy(2)==137
# Il reste sept pièces. La ration est abordable mais le sac est plein.
assert state()[4]==7 and buy(1)==139
assert buy(0)==138
for k in (3,0,0):
 if buy(k)==138:
  snap('pauvre');break
else:raise AssertionError('trop riche pour le test de refus')
print('OK provisions sans carte',frames,d.errors25())
