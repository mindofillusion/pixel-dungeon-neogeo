"""M39. Etat de charge et rendu des cases, reprise pendant le compte a rebours."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-danger'
monitor=True
def vr(n):return struct.unpack('<H',C.string_at(d.vram()+2*n,2))[0]
def check(label):
 go(4)
 s=state()
 q=s[32]
 charge=meta(178)
 tx,ty=word(0x2b2),word(0x2b4)
 vis=C.string_at(w+0x3400,1024)
 cells=[]
 for x in range(21):
  for y in range(13):
   p=tx+x+32*(ty+y)
   t=vr(64*(x+1)+2*y)
   if 168<=t<190:
    assert charge and vis[q] and vis[p] and terrain()[p] in (1,9)
    assert max(abs(p%32-q%32),abs(p//32-q//32))<=2
    assert (t&1)==2-charge
    cells.append(p)
 text=''.join(chr(vr(0x701c+32*x)&255) for x in range(40))
 print(label,s[2],q,charge,cells,text)
 if charge and vis[q]:
  assert len(cells)>=4 and 'RAYON 2 CASES' in text
 snap(label)
 return cells
tap(16)
for floor,tag in [(5,'Goo'),(10,'Tengu'),(15,'DM300'),(20,'Roi'),(25,'Yog')]:
 assert d.geo_savedata_load(2,f'{floor:02}-{tag}.mcr'.encode())==1
 op(2,27)
 assert state()[2]==floor
 if not meta(178):
  for i in range(24):
   s=state()
   if meta(178)==2:break
   a,b=s[1],s[32]
   r=max(abs(a%32-b%32),abs(a//32-b//32))
   if s[3]<22 and s[6]:tap(64)
   elif r<=1 or floor==10 and r<=4:tap(128)
   else:tap(paths(terrain(),a)[b][0])
 assert meta(178)==2,state()
 cells=check(tag+'2')
 save(tag)
 tap(128)
 assert meta(178)==1
 check(tag+'1')
 op(2,27);verify(tag)
 assert meta(178)==2 and cells==check(tag+'reprise')
 tap(128);tap(128)
 assert not meta(178) and not check(tag+'impact')
print('OK cinq rayons',frames,deltas,d.errors25())

