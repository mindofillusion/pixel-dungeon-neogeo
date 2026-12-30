"""M160. Palette du héros touché pendant une attente au premier étage."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-choc160'
monitor=True
for j in range(4):
 if j:tap(8)
 tap(16);go(12)
 s=state();seq=[]
 for i in range(20):
  go(1,128 if i<3 else 0)
  tile,attr=struct.unpack('<HH',C.string_at(d.vram()+2*1408,4))
  pal=attr>>8
  if i==4:snap(str(j))
  seq.append((state()[27],pal))
  assert tile in ((1,2),(121,122),(129,130),(137,138))[j]
 print(j,s[3],state()[3],seq)
 assert state()[14]==s[14]+1 and state()[3]<s[3]
 normal=(16,224,232,240)[j]
 red=102 if j else 96
 assert 7<=sum(p==red for _,p in seq)<=10
 assert all(p in (normal,red) for _,p in seq) and seq[-1]==(0,normal)
 tap(32);tap(128);tap(16)
print('OK quatre palettes et retour au repos',frames,d.errors25())
