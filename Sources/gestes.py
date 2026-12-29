"""M36. Quatre classes et combat contre Yog. Image et son de chaque pas Geolith."""
exec(open("checks.py").read().split("if __name__==")[0])
import wave,array
monitor=True
name+='-gestes'
d.audio25.restype=C.c_void_p
pcm=array.array('h')
step0=go
shoot=False
captured=0
def go(n=1,key=0,start=0):
 global captured
 for i in range(n):
  step0(1,key,start)
  if shoot:
   out.write(enc.compress(C.string_at(fb,320*224*4)))
   pcm.frombytes(C.string_at(d.audio25(),d.count25()*2))
   captured+=1
 return state()
with open('gestes.z','wb') as out:
 for j in range(4):
  if j:tap(8)
  shoot=True;go(24)
  tap(16);go(48)
  assert state()[14]==0 and meta(36)==j
  if j%2==0:
   go(15,9);go(35)
   assert state()[14]==2 and not state()[32] and state()[1]==165,state()
  else:
   tap(32);go(15);tap(16);go(38);tap(16);go(42)
   assert state()[14]==1 and not word(0x462)
  print('classe',j,'images',captured,'tours',state()[14])
  shoot=False;tap(32);tap(128);tap(16)
 assert d.geo_savedata_load(2,b'Yog.mcr')==1
 tap(32);go(22);tap(1)
 shoot=True;go(48);tap(32);tap(16);tap(64);go(70)
 for _ in range(2):tap(8);go(70)
 tap(32);tap(16);tap(8);go(36);tap(16);go(48)
 assert state()[2]==25 and not word(0x462)
 out.write(enc.flush())
with wave.open('gestes.wav','wb') as f:
 f.setparams((2,2,55556,0,'NONE','NONE'));f.writeframes(pcm.tobytes())
print('OK',captured,len(pcm),min(pcm),max(pcm),deltas,d.errors25())
assert max(pcm)>0 and not d.errors25()

