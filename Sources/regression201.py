"""M201. Controller input, FIX, SCB1 and SCB3/4 reads only."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
name+='-m201-'+sys.argv[2]

def v(addr):
 return struct.unpack('<H',C.string_at(d.vram()+2*addr,2))[0]

def row(y):
 return ''.join(chr(v(0x7000+y+32*x)&255) for x in range(40)).strip()

def cell(pos):
 x=pos%32-word(0x2b2)
 y=pos//32-word(0x2b4)
 assert 0<=x<21 and 0<=y<13
 addr=64*(x+1)+2*y
 return v(addr),v(addr+1)>>8

def effects(key):
 seen=[]
 for i in range(42):
  go(1,key if i<3 else 0)
  if v(0x8218)&63:
   seen.append((v(1536),v(1537)>>8,v(0x8418)>>7,v(0x8218)>>7))
   if len(seen)==8:snap('effect')
 print('sprite',seen,'text',row(27),row(28),state()[:15])
 assert seen and not v(0x8218)
 return seen

if sys.argv[2]=='sewers':
 tap(16)
 assert state()[8]==1 and ram()[285:287]==bytes([2,2])
 assert 24 not in terrain() and 25 not in terrain()
 walk(494)
 assert not state()[32] and not state()[33] and not meta(122)
 hp=state()[3]
 for k in [4,4,8,4]:
  tap(k)
  assert state()[3]>=hp and not meta(122)
 go(120)
 assert not row(27),row(27)
 snap('floor')
 walk(516);go(120)
 assert terrain()[state()[1]]==9 and not row(27),row(27)
 snap('water')
 walk(493);go(120)
 assert terrain()[493]==10 and 'OUVRIR LE COFFRE' in row(27),row(27)
 walk(state()[23]);tap(16)
 assert state()[2]==2 and terrain()[826]==24
 # Defeat the guard without stepping on the pressure plate.
 for _ in range(8):
  if not state()[32]:break
  tap(9)
 assert not state()[32]
 cloud=effects(8)
 assert state()[1]==826 and meta(122)==5 and 'POISON' in row(27)
 assert '05 TOURS' in row(28)
 assert {x[0] for x in cloud}==set(range(6421,6425)) and all(x[1]==15 for x in cloud)
 tap(4)
 print('spent',cell(826))
 assert cell(826)==(6425,142) and terrain()[826]==1
 for left in (4,3,2,1,0):
  if left<4:tap(128)
  print('poison',meta(122),row(28))
  assert meta(122)==left and row(28).endswith('TOURS RESTANTS %02d'%left)
  assert 'POISON  -%d PV'%((left+1)//3+1) in row(28)
 snap('spent')
elif sys.argv[2]=='legacy':
 if not aes:go(48,128);go(12)
 tap(16);legacy_traps()
 walk(493)
 hp=state()[3]
 tap(8)
 assert meta(122)==4 and state()[3]==hp
 for i,k in enumerate((4,4,8,4),1):
  tap(k)
  assert state()[3]==hp-i and meta(122)==4-i and 'POISON' in row(28)
  assert (('TURNS LEFT' in row(28)) if not aes else ('TOURS RESTANTS' in row(28)))
 snap('poison')
elif sys.argv[2]=='yog':
 assert state()[2]==25
 tap(1)
 assert state()[34] and not v(0x8218)
 hp=state()[3]
 shot=effects(1)
 assert state()[3]==hp-2 and not meta(124) and 'POING DE FEU' in row(28)
 assert all(6418<=t<=6420 and p==14 for t,p,x,y in shot)
 assert len(set(y for t,p,x,y in shot))>=8 and shot[0][3]>shot[-1][3]
 assert shot[-1][2]==word(0x2be) and shot[-1][3]==504-word(0x2c0)
 snap('impact')
 def walls():
  seen=set()
  for x in range(21):
   for y in range(13):
    i=word(0x2b2)+x+32*(word(0x2b4)+y)
    if terrain()[i]!=4:continue
    tile,palette=cell(i)
    if tile==9:continue
    assert (tile,palette) in [(105,208),(105,9)],(i,tile,palette)
    seen.add(palette)
  print('wall palettes',seen)
  return seen
 walls()
 for key in (4,4,4,2,2,2):tap(key)
 go(40)
 assert walls()=={208,9}
 snap('walls')
else:raise AssertionError(sys.argv)
print('OK regression201',frames,d.errors25())
assert not d.errors25()
