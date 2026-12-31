"""Retail ROM, controller input. Change only the removable card fixture."""
exec(open("persistence.py").read().split("blank=card()")[0])
from compact203 import checksum
name+="-poison206"
def row(y):
 return ''.join(chr(C.string_at(d.vram()+2*(0x7000+y+32*x),1)[0]) for x in range(40)).strip()

if not aes:go(48,128);go(12)
tap(16)
walk(493)
assert terrain()[493]==10
assert not any(state()[32:34])
op(4,28);op(1,26)
edge=bytearray(card())
offset=edge[67]*64
edge[offset+122:offset+126]=struct.pack(">HH",16,3)
edge[offset+56:offset+60]=checksum(edge[offset:offset+832])
inject(edge)
op(2,27);tap(128)
assert (meta(122),meta(124))==(15,0) and word(0x7012)==6 and not word(0x7014)
assert state()[9]==474 and 'POISON  -6' in row(28)
op(8,29)
walk(165)
assert all(terrain()[165+i]!=9 for i in [0,-1,1,-32,32])
op(1,26)
original=card()
index=original[67]*64
def dose(poison,fire):
 image=bytearray(original)
 image[index+122:index+126]=struct.pack(">HH",poison,fire)
 image[index+56:index+60]=checksum(image[index:index+832])
 inject(image)

for bad in (17,255,65535):
 dose(bad,0)
 fail(2,37)
dose(16,0)
op(2,27)
go(24,32);go(6)
assert any("POISON16" in row(y) for y in range(7,22,2))
snap("bag")
tap(32);tap(32)
op(4,28)
for i in range(2):
 if i:op(8,29)
 for left in (15,14,13):
  tap(128)
  loss=1+(left+1)//3
  print(left,meta(122),row(28),state()[3])
  assert meta(122)==left and word(0x7012)==loss
  assert state()[3]=={15:24,14:18,13:13}[left]
  assert row(28)==(f'POISON  -{loss} PV   TOURS RESTANTS {left}' if aes else f'POISON  -{loss} HP   {left} TURNS LEFT')
  if left==15 and i:snap('tick')
dose(16,3);op(2,27)
tap(128)
assert (meta(122),meta(124))==(15,2) and state()[3]==23
assert (word(0x7012),word(0x7016))==(257,6)
assert row(28)==('POISON ET BRULURE  -7 PV' if aes else 'POISON AND BURN  -7 HP'),row(28)
snap('both')
assert not d.errors25()
print('OK stacked damage, bounds, reload',frames)
