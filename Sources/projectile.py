"""M32. Piste matérielle de la colonne 23, depuis le héros jusqu'à la case visée."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-trajet'
monitor=True
def vr(n):return struct.unpack('<H',C.string_at(d.vram()+2*n,2))[0]
def shot(label):
 s=state()
 assert s[58]==7
 job=meta(36)
 dest=s[32+word(0x440)//2]
 dx=dest%32-s[1]%32
 dy=dest//32-s[1]//32
 u=0 if 2*abs(dx)<=abs(dy) else (1 if dx>0 else -1)
 v=0 if 2*abs(dy)<=abs(dx) else (1 if dy>0 else -1)
 weapon=3446+9*job+u+3*v
 route=[]
 for i in range(25):
  go(1,16 if i<3 else 0)
  if not vr(0x8217)&63:continue
  p=(vr(0x8417)>>7,vr(0x8217)>>7,vr(1472),vr(1473)>>8)
  if route and route[-1]==p:continue
  j=len(route)
  route.append(p)
  if j in (0,1,5,8):snap(label+'-'+str(j))
  if job==3:weapon=3469+(((5,6,7,4,0,0,3,2,1)[4+u+3*v]+j)%8)
  expected=(((vr(0x8416)>>7)+dx*2*j)%512,((vr(0x8216)>>7)-dy*2*j)%512,3451+j if job==1 else (weapon if j<8 else 164),[1,3,2,4][job])
  assert p==expected,(p,expected,j,dx,dy)
 print(label,dest,route)
 assert len(route)==9 and state()[14]==s[14]+1 and not vr(0x8217)&63
for j in range(4):
 if j:tap(8)
 tap(16);tap(32);tap(16);tap(32)
 assert not vr(0x8217)&63 and state()[14]==0
 tap(16);shot('classe'+str(j))
 tap(32);tap(128);tap(16)
 assert state()[7]==4
assert d.geo_savedata_load(2,b'Yog.mcr')==1
tap(32);go(22);tap(1)
tap(32);tap(16);tap(8)
shot('poing')
tap(32)
assert not vr(0x8217)&63
print('OK trajectoires',frames,deltas,d.errors25())

