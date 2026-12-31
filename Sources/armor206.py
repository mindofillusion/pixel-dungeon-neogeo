"""Exercise every raw roll / cloth absorption pair against the first rat."""
exec(open("persistence.py").read().split("blank=card()")[0])
from compact203 import checksum
def step(x):return (x*25173+13849)&65535
name+='-armor206'
if not aes:go(48,128);go(12)
tap(16)
op(1,26)
original=card()
index=original[67]*64
tested=set()
for seed in range(256):
 a=step(seed)
 b=step(a)
 raw=1+((a>>8)&1)
 dr=b*3>>16
 if (raw,dr) in tested:continue
 tested.add((raw,dr))
 image=bytearray(original)
 image[index+78:index+80]=seed.to_bytes(2,'big')
 image[index+56:index+60]=checksum(image[index:index+832])
 inject(image);op(2,27)
 assert word(0x2a6)==seed
 tap(128)
 loss=max(0,raw-dr)
 print(seed,raw,dr,loss,state()[3],state()[9],word(0x2a6))
 assert word(0x2a6)==b and state()[3]==30-loss and state()[14]==1
 assert word(0x7010)==int(loss>0)
 if loss:assert word(0x7012)==19*256+loss
 else:
  assert state()[9]==616
  if raw==2:snap('blocked')
assert len(tested)==6 and not d.errors25()
print('OK armor and zero damage',frames)
