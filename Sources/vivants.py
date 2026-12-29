"""M43. Tuiles de repos dans les colonnes Neo Geo."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-poses'
monitor=True
def vr(n):return struct.unpack('<H',C.string_at(d.vram()+2*n,2))[0]
def idle(label,expected):
 go(14)
 s=state();m=s[32]
 x=m%32-word(0x2b2);y=m//32-word(0x2b4)
 addr=64*(x+1)+2*y
 assert 0<=x<21 and 0<=y<13
 print(label,m,word(0x466),vr(addr),s[14])
 assert 1<=word(0x466)<=4
 prev=ram();poses=set()
 for _ in range(244):
  go()
  t=vr(addr)
  if t not in poses:
   poses.add(t);go(1);snap(label+str(t))
 print(label,sorted(poses))
 assert min(poses)>=192 and len(poses)==expected and s[14]==state()[14] and prev==ram()
 tap(32)
 assert word(0x466)==0
 tap(32)
tap(16)
idle('rat',2)
go(3,9)
assert not word(0x466)
go(20)
assert word(0x466)==1 and state()[14]==1
for floor,tag,count in [(5,'Goo',2),(10,'Tengu',2),(15,'DM300',2),(20,'Roi',3),(25,'Yog',7)]:
 assert d.geo_savedata_load(2,f'{floor:02}-{tag}.mcr'.encode())==1
 op(2,27)
 for k in range(12):
  s=state()
  if not meta(178) and C.c_ubyte.from_address(w+0x3400+s[32]).value:break
  tap(64 if s[3]<24 and s[6] else 128 if meta(178) else 1)
 assert state()[7]==0 and not meta(178),state()
 idle(tag,count)
print('OK poses',frames,deltas,d.errors25())

