"""M110. Deux orientations, collision latérale, reprise et franchissement."""
exec(open("checks.py").read().split("if __name__==")[0])
from passages import passage
monitor=True
name+='-pont'
for seed,delta,step in ((7,6,-1),(11,4,32)):
 for _ in range(delta):tap(1)
 tap(16);checkmap()
 assert state()[8]==seed
 edge,q,k=passage(seed,1,state()[44:56])
 tap(9);tap(9)
 p=paths(terrain(),state()[1])
 if seed==11:
  assert not state()[32]
  tap(8);tap(8)
  assert state()[1]==167
  label=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
  assert 'COURANT D AIR' in label,label
 else:walk(min((q-3*k,q+3*k),key=lambda x:len(p[x])))
 before=terrain()
 tap(128)
 m=terrain()
 center=q+5*step
 allowed={q+x*k for x in range(-2,3)}|{q+x*step+y*k for x in range(1,7) for y in (-1,0,1)}
 unexpected=[(i,a,b) for i,(a,b) in enumerate(zip(before,m)) if a!=b and i not in allowed]
 print('hors secteur',unexpected)
 # La fouille en 559 est aussi à portée du piège 494.
 assert unexpected==([(494,24,25)] if seed==7 else [])
 assert m[center]==10 and m[q+step]==1
 assert m.count(12)==6 and m.count(44)+m.count(45)==3
 for i in range(2,5):
  j=q+i*step
  assert m[j]==(44 if k==1 else 45) and m[j-k]==m[j+k]==12,(j,m[j],m[j-k],m[j+k])
 mid=q+3*step
 walk(mid);go(100);snap('passerelle'+str(seed))
 def tile110(pos):
  addr=(pos%32-word(0x2b2)+1)*64+2*(pos//32-word(0x2b4))
  return struct.unpack('<H',C.string_at(d.vram()+2*addr,2))[0]
 print('VRAM',tile110(mid),tile110(mid+k),tile110(mid-k))
 assert tile110(mid)==(3432 if k==1 else 3433)
 assert tile110(mid+k)==tile110(mid-k)==3431
 s=state()
 for key in ((4,8) if k==1 else (1,2)):
  tap(key)
  assert state()[1]==mid and state()[14]==s[14]
 if 'ram' in sys.argv:op(4,28);walk(q);op(8,29)
 else:save('pont');walk(q);op(2,27);verify('pont')
 assert state()[1]==mid and terrain()[mid]==m[mid]
 walk(q+5*step);go(15);snap('tresor'+str(seed))
 tap(16);assert state()[18]&4
 walk(q)
 print('OK traversée',seed,mid,k,state()[14])
 tap(32);tap(128);tap(16)
print('OK deux passerelles',frames,d.errors25())
