"""M84. Cent quarante-quatre trajectoires depuis six cases du premier etage."""
exec(open("lancer.py").read().split("s=state();old=ram()")[0])
name+='-trajets'
yes=no=0
for position in (195,196,197,198,163,227):
 walk(position)
 s=state();m=terrain();old=ram()
 assert s[1]==position and old[156]
 choose();tap(64)
 vis=C.string_at(w+0x3400,1024)
 for key,dx,dy in [(1,0,-1),(9,1,-1),(8,1,0),(10,1,1),(2,0,1),(6,-1,1),(4,-1,0),(5,-1,-1)]:
  p=position;openpath=True
  for dist in range(1,4):
   tap(key)
   if openpath:
    if dx and dy and m[p+dx] in (4,5,12) and m[p+32*dy] in (4,5,12):openpath=False
    p+=dx+32*dy
    openpath=openpath and vis[p] and m[p] not in (4,5,12) and p not in s[22:24]+s[32:36]
   expected=p if openpath and m[p] in (1,25) else 0
   assert word(0x4482)==expected,(position,key,dist,expected,word(0x4482))
   if expected:yes+=1
   else:
    no+=1;tap(16)
    assert state()[58]==36 and ram()==old
 assert state()[14]==s[14] and old==ram()
 tap(32);tap(32);tap(32);tap(32);tap(32)
 assert state()[7]==0
assert yes+no==144 and yes and no
print('OK trajectoires',yes,no,frames,d.errors25())

