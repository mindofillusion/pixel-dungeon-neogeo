"""Prise continue du port 1, image BGRA et son PCM issus du même appel du cœur."""
exec(open("checks.py").read().split("if __name__==")[0])
import wave,array
d.audio25.restype=C.c_void_p
pcm=array.array('h')
keys={70:16,155:9,192:9,230:2,261:4,292:4,337:16,413:32,544:32,595:1,624:1,652:8,685:8,718:128,755:128}
monitor=True
with open('extrait.z','wb') as out:
 for i in range(840):
  go(1,next((v for t,v in keys.items() if t<=i<t+3),0))
  if i%2==0:out.write(enc.compress(C.string_at(fb,320*224*4)))
  pcm.frombytes(C.string_at(d.audio25(),d.count25()*2))
 out.write(enc.flush())
with wave.open('jeu.wav','wb') as f:
 f.setparams((2,2,55556,0,'NONE','NONE'));f.writeframes(pcm.tobytes())
assert sum(deltas.values())==840 and max(pcm)>0 and word(0x432)>0
print('OK 840 images',len(pcm),min(pcm),max(pcm),'fx',word(0x432),deltas,d.errors25())
