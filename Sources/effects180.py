"""M180. Une commande d'effet par action et signal PCM sur le SER5."""
exec(open("checks.py").read().split("if __name__==")[0])
import array
name+='-effects180'
monitor=True
d.audio25.restype=C.c_void_p
def use(expected,key=16):
 go(100)
 base=word(0x432);cmd=[];sound=array.array('h')
 for t in range(90):
  go(1,key if t<3 else 0)
  if word(0x422):cmd.append(word(0x422))
  sound.frombytes(C.string_at(d.audio25(),d.count25()*2))
 print(expected,state()[9],cmd,word(0x432)-base,min(sound),max(sound))
 assert expected in cmd and word(0x432)==base+1 and min(sound)<0<max(sound)
for seed in (1,2):
 if seed==2:tap(1)
 tap(16)
 walk(state()[41]);tap(16)
 tap(32);tap(64);tap(4);tap(128)
 use(51 if seed==1 else 53)
 tap(32);tap(128);tap(16)
for _ in range(3):tap(1)
tap(16)
assert state()[8]==5
tap(9);tap(9);walk(195)
tap(32);tap(64);tap(1);tap(128)
use(52)
while state()[14]<260:go(3,128);go(3)
tap(32);tap(64)
use(50)
print('OK quatre effets',frames,d.errors25())
