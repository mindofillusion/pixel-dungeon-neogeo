"""M92. Lire les poses royales sur les quatre cartes apres le roi nain."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-royale92'
monitor=True
tap(16)
def poses(key,label):
 before=state()[14];seq=[]
 for i in range(16):
  go(1,key if i<3 else 0)
  tile,attr=struct.unpack('<HH',C.string_at(d.vram()+2*1408,4))
  idx=tile-(3271+50*j)
  assert 0<=idx<10 and attr>>8 in ([21,101] if j==0 else [221+8*j,102]),(j,idx,attr>>8)
  if idx not in seq and idx>=2:snap(str(j)+label+str(idx))
  seq.append(idx)
 print(j,label,seq)
 assert state()[14]==before+1
 return seq
for j in range(4):
 assert d.geo_savedata_load(2,('Roi%d.mcr'%j).encode())==1
 op(2,27);go(12)
 assert meta(36)==j and meta(180)==4
 walkframes=poses(4,'pas')
 assert {2,3,4,5}.issubset(walkframes) and state()[1]==334
 tap(8)
 while state()[2]<22:
  walk(state()[23]);tap(16)
 for i in range(120):
  s=state()
  target=next((m for m in s[32:36] if m and abs(m%32-s[1]%32)<=1 and abs(m//32-s[1]//32)<=1),None)
  if target:break
  tap(paths(terrain(),s[1])[s[32]][0])
 else:raise AssertionError('sans ennemi proche')
 go(12)
 seq=poses({-33:5,-32:1,-31:9,-1:4,1:8,31:6,32:2,33:10}[target-s[1]],'attaque')
 assert [n for n in seq if n>=7]==[7,7,7,8,8,8,9,9,9]
assert not d.errors25()
print('OK quatre tenues royales',frames,deltas)

