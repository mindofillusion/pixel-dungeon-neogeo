"""M156. Protection de Yog et du roi, tirs sur le corps ou les renforts."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-renforts156'
monitor=True
tap(16)
def aim(i):
 tap(32);tap(16)
 for _ in range(4):
  if word(0x440)==2*i:break
  tap(8)
 go(10)
 assert state()[58]==7 and word(0x440)==2*i,state()
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(i,line,state()[32:40])
 assert 'DEGATS' in line
 return int(line[7:9])
def shoot(i,expected):
 s=state()
 before=ram()
 assert aim(i)==expected
 snap(str(s[2])+'-'+str(i)+'-'+str(s[37]))
 tap(32);tap(32)
 assert s[14]==state()[14] and before==ram()
 assert aim(i)==expected
 tap(16)
 assert state()[14]==s[14]+1 and state()[36+i]==max(0,s[36+i]-expected),state()
assert d.geo_savedata_load(2,b'Yog.mcr')==1
op(2,27);tap(1)
shoot(0,1)
for _ in range(3):shoot(1,5)
assert not state()[33] and state()[34]
shoot(0,2)
assert d.geo_savedata_load(2,b'20-Roi.mcr')==1
op(2,27)
print('roi',state(),meta(80))
shoot(0,3 if not meta(178) else 5)
shoot(1,5)
print('OK protections et renforts',frames,d.errors25())
