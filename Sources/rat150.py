"""M150. Un seul rat désigné, deux cadeaux exclusifs."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-fetide'
monitor=True
for _ in range(3):tap(1)
tap(16)
walk(state()[23]);tap(16)
walk(824);tap(16)
print('quete',state(),ram()[127])
assert state()[8]==4 and ram()[127]==5 and state()[37]==15 and state()[9]==545
tap(16);assert state()[37]==15
save('chasse');op(2,27);verify('chasse')
gas=0
animation=False
for _ in range(160):
 s=state()
 if not s[33]:break
 if C.c_ubyte.from_address(w+0x3400+s[33]).value and s[37]==15:
  if not animation:
   go(20)
   addr=64*(s[33]%32+1-word(0x2b2))+2*(s[33]//32-word(0x2b4))
   poses=set()
   for _ in range(48):
    go(1)
    tile,attr=struct.unpack('<HH',C.string_at(d.vram()+2*addr,4))
    poses.add((tile,attr>>8))
   print('nuage',poses)
   assert poses=={(3434+i,251) for i in range(4)}
   assert state()[14]==s[14]
   animation=True
   snap('nuage')
  tap(32);tap(16);tap(64)
  for _ in range(4):
   if word(0x440)==2:break
   tap(8)
  label=''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
  assert 'RAT FETIDE' in label,label
  snap('cible');tap(32);tap(32)
 tap(paths(terrain(),s[1])[s[33]][0])
 if s[37]>7 and 0<state()[37]<=7:
  print('gaz',s[37],state()[37],state()[14]-s[14],state()[9])
  assert state()[14]==s[14]+2 and state()[9]==547
  snap('gaz')
  gas+=1
  op(4,28);op(8,29)
assert gas==1 and animation
print('retour',state())
assert state()[19]&2 and state()[19]!=15
walk(824);save('prime')
for k in range(2):
 if k:op(2,27);verify('prime')
 tap(16);assert state()[58]==20
 if k:tap(8)
 tap(16)
 assert ram()[127]==6+k and meta(102+k*2)==1 and terrain()[824]==1
 op(4,28);op(8,29)
 assert ram()[127]==6+k and terrain()[824]==1
print('OK deux primes rat fetide',frames,d.errors25())
