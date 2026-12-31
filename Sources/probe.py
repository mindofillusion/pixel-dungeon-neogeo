"""Essai en lecture seule sur le banc temporaire. Aucun patch de la mémoire du jeu."""
from pathlib import Path
import ctypes as C,struct,zlib,sys,os,json,hashlib,zipfile
if not __debug__ or os.environ.get("PD_BENCH") != str(Path.cwd()):raise SystemExit("Use test-geolith.sh")
aes=sys.argv[1]=='aes'
name=sys.argv[1]
cart=bytearray(Path('arcade.neo' if 'arcade' in sys.argv else 'duel.neo' if 'duel' in sys.argv else 'demo.neo').read_bytes());bios=(Path(os.environ["PD_BIOS"])/("aes.zip" if aes else "neogeo.zip")).read_bytes()
sha=hashlib.sha256(cart).hexdigest()
d=C.CDLL("./bench.so")
d.boot.argtypes=[C.c_void_p,C.c_size_t,C.c_char_p,C.c_size_t,C.c_int]
for f in ['step','workram','vram']:getattr(d,f).restype=C.c_void_p
d.set_region25(0)
assert d.boot((C.c_uint8*len(cart)).from_buffer(cart),len(cart),bios,len(bios),int(not aes))==1
d.board(0)
w=d.workram()
frames=0
# Capture vidéo facultative, une image sur quatre pendant la traversée.
film=open('film.z','wb') if aes and '--film' in sys.argv else None
enc=zlib.compressobj(2)
record=False
route=[]
frameset=[]
deltas={}
monitor=False
def word(offset):return int.from_bytes(C.string_at(w+offset,2),'big')
def state():return struct.unpack(">64H",C.string_at(w+528,128))
def go(n=1,key=0,start=0):
 global fb,frames
 for _ in range(n):
  old=word(0x200)
  vs=word(0x28c)
  t=word(0x21a)
  fb=d.step(key,start)+16*320*4
  frames+=1
  if film and record and frames%4==0:
   film.write(enc.compress(C.string_at(fb,320*224*4)))
  if monitor:
   diff=((word(0x200)-old)&65535,(word(0x28c)-vs)&65535)
   deltas[diff]=deltas.get(diff,0)+1
   assert d.errors25()==0
 return state()
def chunk(t,b):return struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
def snap(label):
 raw=C.string_at(fb,320*224*4)
 rgb=bytearray(320*224*3)
 for i in range(3):rgb[i::3]=raw[2-i::4]
 scan=b''.join(b'\0'+rgb[i:i+960] for i in range(0,len(rgb),960))
 png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',320,224,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(scan))+chunk(b'IEND',b'')
 Path(name+'-'+label+'.png').write_bytes(png)
 print(label,state()[:10],'errors',d.errors25(),flush=True)

def tap(k):
 route.append(k);go(3,k);go(7)
def terrain():return C.string_at(w+0x3000,1024)
for f in range(800):
 s=go()
 if s[0]==0x684e and s[5]>4:break
print("boot",f,sha,flush=True)
go(15);snap('depart')
print('init',state()[32:42])

from reference import make,paths
def checkmap():
 m,ch,mobs,gates=make(state()[8],state()[2],ram()[169],first_traps=ram()[169]<10)
 dif=[(i,x,y) for i,(x,y) in enumerate(zip(m,terrain())) if x!=y]
 assert not dif,(len(dif),dif[:10])
 assert tuple(ch)==state()[40:42]
 assert tuple(mobs)==state()[32:36]
 assert tuple(gates)==state()[44:56]
def inspect():
 print('hero',state()[:5],'mob',state()[32:42],'event',state()[9],flush=True)
def walk(target):
 for _ in range(160):
  s=state()
  if s[1]==target:return
  assert s[3]>0 and s[7]==0,s
  if s[3]<13 and s[6]:tap(64);continue
  path=paths(terrain(),s[1])[target]
  for rat in s[32:36]:
   if rat and rat-s[1] in (32,-32,1,-1):
    path=[{32:2,-32:1,1:8,-1:4}[rat-s[1]]];break
  tap(path[0])
  if state()[1]==s[1] and state()[14]==s[14]:
   inspect();raise AssertionError((s,path[:4]))
 raise AssertionError(('timeout',target,state()))

