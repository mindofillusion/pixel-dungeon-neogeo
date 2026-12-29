"""Cinq scènes de jeu du SER5 depuis les cartes créées par guardians.py."""
exec(open("checks.py").read().split("if __name__==")[0])
import wave,array
monitor=True
prefix=name+'-gardienscombat'
name+='-extrait'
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
   if captured%3==0:out.write(enc.compress(C.string_at(fb,320*224*4)))
   pcm.frombytes(C.string_at(d.audio25(),d.count25()*2))
   captured+=1
 return state()
with open('combats.z','wb') as out:
 for stage in range(5,26,5):
  assert d.geo_savedata_load(2,(prefix+str(stage)+'.mcr').encode())==1
  if state()[7]==4:tap(32);go(22)
  else:op(2,27)
  assert state()[2]==stage and state()[7]==0
  print(stage,captured)
  shoot=True;go(45)
  fight()
  go(48-captured%3)
  shoot=False
 out.write(enc.flush())
with wave.open('combats.wav','wb') as f:
 f.setparams((2,2,55556,0,'NONE','NONE'));f.writeframes(pcm.tobytes())
print('OK',captured,len(pcm),min(pcm),max(pcm),d.errors25())
assert captured%3==0 and max(pcm)>0 and not d.errors25()
