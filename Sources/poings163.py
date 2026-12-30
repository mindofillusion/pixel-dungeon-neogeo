"""M163. Les deux poings suivent les poses 0,0,1 de l'archive."""
exec(open("renforts156.py").read().split("shoot(0,1)")[0])
name+='-poings163'
def poses():
 s=state();before=ram()
 addr=[64*(p%32+1-word(0x2b2))+2*(p//32-word(0x2b4)) for p in s[33:35]]
 seq=[]
 for i in range(90):
  go(1)
  pair=[struct.unpack('<HH',C.string_at(d.vram()+2*a,4)) for a in addr]
  assert [a>>8 for t,a in pair]==[211,212],pair
  assert pair[1][0]==pair[0][0]+2
  if pair[0][0] not in seq:snap(str(pair[0][0]))
  seq.append(pair[0][0])
 print('poings',seq.count(3438),seq.count(3439))
 assert seq.count(3438)==60 and seq.count(3439)==30
 assert ram()==before and state()[14]==s[14]
go(15);poses()
save('deux');op(2,27);verify('deux')
poses()
for _ in range(3):shoot(1,5)
assert not state()[33] and state()[34]
go(36);snap('un')
print('OK deux poings, reprise et disparition',frames,d.errors25())
