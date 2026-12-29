"""M80. Visee diagonale et mouvement du sprite de graine."""
exec(open("lancer.py").read().split("s=state();old=ram()")[0])
name+='-angle'
def vr(n):return struct.unpack('<H',C.string_at(d.vram()+2*n,2))[0]
s=state();m=terrain();old=ram()
choose();tap(64)
possible=[]
for key,dx,dy in [(5,-1,-1),(9,1,-1),(6,-1,1),(10,1,1)]:
 tap(key);go(5)
 p=s[1]+32*dy+dx
 clear=m[s[1]+dx] not in (4,5,12) or m[s[1]+32*dy] not in (4,5,12)
 valid=clear and m[p]==1 and p not in s[32:36] and C.c_ubyte.from_address(w+0x3400+p).value
 print('angle',key,p,m[p],word(0x4482))
 assert word(0x4482)==(p if valid else 0)
 if valid:possible.append((key,p,dx,dy))
assert possible and ram()==old
key,p,dx,dy=possible[0]
tap(32);tap(64);tap(key);go(6);snap('visee')
route=[]
for i in range(25):
 go(1,16 if i<3 else 0)
 if not vr(0x8217)&63:continue
 a=(vr(0x8417)>>7,vr(0x8217)>>7,vr(1472),vr(1473)>>8)
 if route and route[-1]==a:continue
 j=len(route);route.append(a)
 expected=(((vr(0x8416)>>7)+dx*2*j)%512,((vr(0x8216)>>7)-dy*2*j)%512,289 if j<8 else 164,2)
 assert a==expected,(a,expected)
 if j==4:snap('vol')
assert len(route)==9 and state()[14]==s[14]+1 and not vr(0x8217)&63 and meta(162)==p
print('OK trajectoire',route,frames,d.errors25())

