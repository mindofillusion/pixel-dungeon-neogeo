"""M74. Consultation, retour a la couleur choisie et consommation de rosee."""
import math
exec(open("checks.py").read().split("if __name__==")[0])
name+='-rosee'
monitor=True
for i in range(4):tap(1)
tap(16)
def open74():
 tap(32);tap(64);tap(1);tap(8);tap(64);go(5)
 assert state()[58]==131
def line():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
open74();snap('vide');tap(16)
assert state()[9]==419 and state()[14]==0
# M205: let the adjacent rat deal enough damage for an uncapped dew heal.
for _ in range(12):
 if state()[3]<=word(0x448)-4:break
 tap(128)
assert 0<state()[3]<=word(0x448)-4
tap(9);tap(9);walk(195)
assert ram()[158]==1
save('goutte')
s=state();open74();snap('une')
print('soin',line(),s[:15])
tap(32);assert state()[58]==17
tap(32);tap(32);tap(32)
assert state()[7]==0 and ram()[158]==1 and state()[14]==s[14]
if state()[3]==word(0x448):
 open74();tap(16)
 assert state()[9]==420 and ram()[158]==1
else:
 h=state()[3];cap=word(0x448);gain=min(cap-h,math.ceil(cap/20))
 open74()
 assert ('SOIN  %02d PV'%gain) in line()
 tap(16)
 assert ram()[158]==0 and state()[14]==s[14]+1 and state()[3]==min(cap,h+gain+int(state()[14]%10==0))
 snap('bu')
op(2,27);verify('goutte')
assert ram()[158]==1
tap(64)
assert state()[3]==word(0x448)
t=state()[14];open74();tap(16)
assert state()[9]==420 and state()[14]==t and ram()[158]==1
op(2,27);verify('goutte')
src=open('herbe.py').read()
exec(src[src.index('for floor in range(1,5):'):src.index("save('plein')")])
save('pleine')
s=state();open74();snap('pleine')
print('pleine',line())
assert s[3]<word(0x448) and ram()[158]==10 and 'SOIN  %02d PV'%(word(0x448)-s[3]) in line()
tap(16)
assert state()[14]==s[14]+1 and not ram()[158]
save('vide')
op(2,27);verify('vide')
assert not ram()[158]
print('OK rosee',frames,deltas,d.errors25())

