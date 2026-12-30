"""M157. Eau du bassin, pression au tir et reprise entre deux assauts."""
exec(open("renforts156.py").read().split("shoot(0,1)")[0])
name+='-putride157'
def advice(i,txt):
 before=ram()
 aim(i);tap(64);go(10)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(line)
 assert txt in line
 snap(str(i)+'-'+str(state()[37]))
 tap(32);tap(32)
 assert before==ram()
assert terrain()[state()[33]]==9
advice(0,'2 POINGS')
advice(1,'EAU +1 PV')
shoot(1,5)
assert state()[37]==9
save('interruption')
for i in range(2):
 if i:op(2,27);verify('interruption')
 tap(128)
 print('repousse',state()[37])
 assert state()[37]==10
 shoot(1,5);shoot(1,5)
 assert not state()[33] and state()[34]
 advice(0,'1 POING ')
for _ in range(3):shoot(2,5)
assert not any(state()[33:35])
advice(0,'SANS PROTECTION')
shoot(0,5)
print('OK eau, reprise, trois protections',frames,d.errors25())
