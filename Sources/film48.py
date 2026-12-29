"""M48. Extraits pris dans la meme traversee avec les effets du coeur."""
import array,wave
d.audio25.restype=C.c_void_p
out48=open('gestes.z','wb')
pcm48=array.array('h')
step48=go
length48=0
left48=0
scenes48=set()
def go(n=1,key=0,start=0):
 global length48,left48
 for i in range(n):
  s=step48(1,key,start)
  if s[7]==0 and s[2] in (5,10,15,20,25) and s[32] and s[2] not in scenes48:
   if meta(178)==2 or s[2]==10 and ram()[96] or s[2] in (20,25) and s[33]:
    scenes48.add(s[2]);left48=128
    print('COMBAT',s[2],length48,frames)
  if s[7]==0 and s[2]==26 and 26 not in scenes48:
   scenes48.add(26);left48=106
   print('TEMPLE',length48,frames)
  if left48:
   out48.write(enc.compress(C.string_at(fb,320*224*4)))
   pcm48.frombytes(C.string_at(d.audio25(),d.count25()*2))
   left48-=1;length48+=1
 return state()
def reel(label,hold=0):
 global left48
 print('CLIP',label,length48,frames)
 left48=hold
 go(hold)
def close48():
 out48.write(enc.flush());out48.close()
 with wave.open('gestes.wav','wb') as f:
  f.setparams((2,2,55556,0,'NONE','NONE'));f.writeframes(pcm48.tobytes())
 print('FILM',length48,len(pcm48),min(pcm48),max(pcm48),sorted(scenes48))
 assert length48>900 and max(pcm48)>0

